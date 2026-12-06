#!/usr/bin/env python3
"""Generate the self-hosted assets used by the profile README.

Outputs (written to --out, which the workflow publishes to the `output` branch):

  stars.json                  Shields.io endpoint badge: total stars across public repos (REST API)
  contributions-dark.svg      Contribution calendar rendered from the GraphQL contribution calendar
  contributions-light.svg
  streak-dark.svg             Streak card from the maintained streak-stats.demolab.com service
  streak-light.svg

Each component is independent: if one fails, the others are still written and the
previously published file for the failed component is left untouched, so the README
never points at a missing or broken image. The script exits non-zero if any component
failed so the workflow run is flagged.

Only the Python standard library is used. The token is read from GITHUB_TOKEN and is
never printed.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Callable
from xml.sax.saxutils import escape

API_URL = "https://api.github.com"
GRAPHQL_URL = "https://api.github.com/graphql"
STREAK_URL = "https://streak-stats.demolab.com/"
USER_AGENT = "profile-assets-generator"

# Visual palette (F1 telemetry: carbon-black, graphite, restrained racing red).
CALENDAR_THEMES = {
    "dark": {
        "levels": ["#161b22", "#450a0a", "#7f1d1d", "#b91c1c", "#e10600"],
        "text": "#8b949e",
    },
    "light": {
        "levels": ["#ebedf0", "#fecaca", "#f87171", "#dc2626", "#991b1b"],
        "text": "#57606a",
    },
}

STREAK_THEMES = {
    "dark": {
        "background": "00000000",
        "stroke": "262C36",
        "ring": "E10600",
        "fire": "E10600",
        "currStreakNum": "F0F2F5",
        "sideNums": "E6EDF3",
        "currStreakLabel": "E10600",
        "sideLabels": "C9D1D9",
        "dates": "8B949E",
    },
    "light": {
        "background": "00000000",
        "stroke": "D0D7DE",
        "ring": "C81E1E",
        "fire": "C81E1E",
        "currStreakNum": "1F2328",
        "sideNums": "1F2328",
        "currStreakLabel": "C81E1E",
        "sideLabels": "1F2328",
        "dates": "656D76",
    },
}

LEVELS = {
    "NONE": 0,
    "FIRST_QUARTILE": 1,
    "SECOND_QUARTILE": 2,
    "THIRD_QUARTILE": 3,
    "FOURTH_QUARTILE": 4,
}

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


# --------------------------------------------------------------------------- HTTP


class HttpError(RuntimeError):
    pass


def http(
    url: str,
    *,
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    retries: int = 3,
    timeout: int = 30,
) -> bytes:
    """Perform a request with bounded retries on transient failures."""
    hdrs = {"User-Agent": USER_AGENT, **(headers or {})}
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(url, data=data, headers=hdrs)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            # Retry only on rate limiting and server-side errors.
            last_error = HttpError(f"HTTP {exc.code} from {urllib.parse.urlsplit(url).netloc}")
            if exc.code not in (429, 500, 502, 503, 504):
                break
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = HttpError(f"network error contacting {urllib.parse.urlsplit(url).netloc}: {exc}")
        if attempt < retries:
            time.sleep(2 ** attempt)
    raise last_error or HttpError("request failed")


def github_headers(token: str | None) -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


# --------------------------------------------------------------------------- output


def write_if_changed(path: Path, content: str) -> bool:
    """Atomically write `content` to `path` only when it differs. Returns True if written."""
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)
    return True


def validate_svg(svg: str, *, must_contain: list[str] = ()) -> None:
    head = svg.lstrip()[:200].lower()
    if not (head.startswith("<svg") or head.startswith("<?xml")) or "</svg>" not in svg[-200:].lower():
        raise ValueError("response is not a complete SVG document")
    for needle in must_contain:
        if needle not in svg:
            raise ValueError(f"SVG is missing expected content {needle!r}")


# --------------------------------------------------------------------------- stars


def fetch_total_stars(user: str, token: str | None) -> tuple[int, int]:
    """Sum stargazers across all public repositories owned by `user`."""
    total, repos, page = 0, 0, 1
    while True:
        query = urllib.parse.urlencode({"type": "owner", "per_page": 100, "page": page})
        url = f"{API_URL}/users/{urllib.parse.quote(user)}/repos?{query}"
        batch = json.loads(http(url, headers=github_headers(token)))
        if not isinstance(batch, list):
            raise ValueError("unexpected response from repositories endpoint")
        for repo in batch:
            if repo.get("private"):
                continue
            total += int(repo.get("stargazers_count", 0))
            repos += 1
        if len(batch) < 100:
            return total, repos
        page += 1


def build_stars(user: str, token: str | None, out: Path) -> str:
    total, repos = fetch_total_stars(user, token)
    badge = {
        "schemaVersion": 1,
        "label": "STARS",
        "message": str(total),
        "color": "E10600",
        "labelColor": "161B22",
        "cacheSeconds": 1800,
    }
    changed = write_if_changed(out / "stars.json", json.dumps(badge, indent=2) + "\n")
    return f"{total} stars across {repos} public repositories ({'updated' if changed else 'unchanged'})"


# --------------------------------------------------------------------------- contribution calendar

CALENDAR_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays { date weekday contributionCount contributionLevel }
        }
      }
    }
  }
}
"""


def fetch_calendar(user: str, token: str | None) -> dict:
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required for the GraphQL contribution calendar")
    body = json.dumps({"query": CALENDAR_QUERY, "variables": {"login": user}}).encode()
    headers = {**github_headers(token), "Content-Type": "application/json"}
    payload = json.loads(http(GRAPHQL_URL, data=body, headers=headers))
    if payload.get("errors"):
        messages = "; ".join(e.get("message", "unknown error") for e in payload["errors"])
        raise RuntimeError(f"GraphQL error: {messages}")
    user_data = (payload.get("data") or {}).get("user")
    if not user_data:
        raise RuntimeError(f"user {user!r} not found")
    calendar = user_data["contributionsCollection"]["contributionCalendar"]
    if not calendar.get("weeks"):
        raise RuntimeError("contribution calendar is empty")
    return calendar


def render_calendar_svg(calendar: dict, theme: str) -> str:
    """Render a GitHub-style contribution calendar as a static, responsive SVG."""
    colors = CALENDAR_THEMES[theme]
    cell, gap = 10, 3
    step = cell + gap
    left, top = 30, 20
    weeks = calendar["weeks"]
    grid_w = len(weeks) * step - gap
    width = left + grid_w + 2
    footer_y = top + 7 * step + 16
    height = footer_y + 6

    parts: list[str] = []
    text_style = f'fill="{colors["text"]}" font-family="{FONT}" font-size="10"'

    # Month labels: placed on the first week whose first day starts a new month.
    last_month, last_x = None, -100
    for i, week in enumerate(weeks):
        days = week["contributionDays"]
        if not days:
            continue
        first = dt.date.fromisoformat(days[0]["date"])
        if first.month != last_month:
            x = left + i * step
            if x - last_x >= 3 * step and i < len(weeks) - 2:
                parts.append(f'<text x="{x}" y="{top - 7}" {text_style}>{first.strftime("%b")}</text>')
                last_x = x
            last_month = first.month

    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'<text x="0" y="{top + row * step + cell - 1}" {text_style}>{label}</text>')

    for i, week in enumerate(weeks):
        for day in week["contributionDays"]:
            level = LEVELS.get(day.get("contributionLevel", "NONE"), 0)
            x = left + i * step
            y = top + int(day["weekday"]) * step
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" '
                f'fill="{colors["levels"][level]}"/>'
            )

    total = int(calendar["totalContributions"])
    summary = f"{total:,} contribution{'s' if total != 1 else ''} in the last year"
    parts.append(f'<text x="{left}" y="{footer_y}" {text_style}>{escape(summary)}</text>')

    # Legend (right-aligned).
    legend_x = left + grid_w - 5 * step + gap
    parts.append(f'<text x="{legend_x - 6}" y="{footer_y}" text-anchor="end" {text_style}>Less</text>')
    for lvl, color in enumerate(colors["levels"]):
        parts.append(
            f'<rect x="{legend_x + lvl * step}" y="{footer_y - cell + 1}" width="{cell}" '
            f'height="{cell}" rx="2" fill="{color}"/>'
        )
    parts.append(
        f'<text x="{legend_x + 5 * step + 3}" y="{footer_y}" {text_style}>More</text>'
    )
    # Extend width so the "More" label is not clipped.
    width += 30

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(summary)}">\n'
        f"<title>{escape(summary)}</title>\n" + "\n".join(parts) + "\n</svg>\n"
    )


def build_contributions(user: str, token: str | None, out: Path) -> str:
    calendar = fetch_calendar(user, token)
    changed = []
    for theme in CALENDAR_THEMES:
        svg = render_calendar_svg(calendar, theme)
        validate_svg(svg)
        if write_if_changed(out / f"contributions-{theme}.svg", svg):
            changed.append(theme)
    return (
        f"{calendar['totalContributions']} contributions in the last year "
        f"({'updated: ' + ', '.join(changed) if changed else 'unchanged'})"
    )


# --------------------------------------------------------------------------- streak


def build_streak(user: str, timezone: str, out: Path) -> str:
    base = {"user": user, "timezone": timezone}

    # 1. Validate the underlying data first; the service renders errors as SVG cards,
    #    so a 200 response alone does not guarantee a real streak card.
    data = json.loads(http(f"{STREAK_URL}?{urllib.parse.urlencode({**base, 'type': 'json'})}"))
    if "error" in data or "currentStreak" not in data or "longestStreak" not in data:
        raise RuntimeError(f"streak service returned an error: {data.get('error', 'missing fields')}")
    current = int(data["currentStreak"]["length"])
    longest = int(data["longestStreak"]["length"])

    # 2. Fetch and validate both theme variants before writing either.
    rendered: dict[str, str] = {}
    for theme, params in STREAK_THEMES.items():
        query = urllib.parse.urlencode(
            {**base, "hide_border": "true", "disable_animations": "true", **params}
        )
        svg = http(f"{STREAK_URL}?{query}").decode("utf-8")
        validate_svg(svg, must_contain=["Current Streak", "Longest Streak"])
        rendered[theme] = svg

    changed = [t for t, svg in rendered.items() if write_if_changed(out / f"streak-{t}.svg", svg)]
    return (
        f"current streak {current}, longest streak {longest}, total {data.get('totalContributions')} "
        f"({'updated: ' + ', '.join(changed) if changed else 'unchanged'})"
    )


# --------------------------------------------------------------------------- main


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--user", required=True, help="GitHub username")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    parser.add_argument("--timezone", default="UTC", help="IANA timezone used for streak day boundaries")
    parser.add_argument(
        "--only", nargs="*", choices=["stars", "contributions", "streak"], help="run a subset of components"
    )
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or None
    args.out.mkdir(parents=True, exist_ok=True)

    components: dict[str, Callable[[], str]] = {
        "stars": lambda: build_stars(args.user, token, args.out),
        "contributions": lambda: build_contributions(args.user, token, args.out),
        "streak": lambda: build_streak(args.user, args.timezone, args.out),
    }
    selected = args.only or list(components)

    failures, lines = 0, []
    for name in selected:
        try:
            result = components[name]()
            print(f"[ok] {name}: {result}")
            lines.append(f"| {name} | ok | {result} |")
        except Exception as exc:  # noqa: BLE001 - keep other components running
            failures += 1
            print(f"::warning title={name} failed::{exc} (previous asset kept)")
            lines.append(f"| {name} | failed | {exc} (previous asset kept) |")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write("### Profile assets\n\n| Component | Status | Details |\n|---|---|---|\n")
            fh.write("\n".join(lines) + "\n\n")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
