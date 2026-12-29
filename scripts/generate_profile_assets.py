#!/usr/bin/env python3
"""Generate the self-hosted assets used by the profile README.

Outputs (written to --out, which the workflow publishes to the `output` branch):

  stars.json                  Shields.io endpoint badge: total stars across public repos (REST API)
  contributions-dark.svg      Contribution calendar rendered from the GraphQL contribution calendar
  contributions-light.svg
  streak-dark.svg             Self-hosted streak card calculated from GitHub GraphQL contribution history
  streak-light.svg
  github-racecar-dark.svg     Pure SVG + CSS animated top-down F1 race car eating commit squares
  github-racecar.svg

All contribution visualizations (calendar, streak, and race car) share a single GitHub GraphQL
fetch so totals, streaks, and intensity levels stay synchronized. If `PROFILE_TOKEN` is set in the
environment it is preferred over `GITHUB_TOKEN` (allowing private contributions when a PAT with
`read:user` is configured).

Each component is independent: if one fails, the others are still written and the previously
published file for the failed component is left untouched, so the README never points at a missing
or broken image. The script exits non-zero if any component failed so the workflow run is flagged.

Only the Python standard library is used. Tokens are never printed.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from pathlib import Path
from typing import Any, Callable
from xml.sax.saxutils import escape

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None  # type: ignore[assignment]

API_URL = "https://api.github.com"
GRAPHQL_URL = "https://api.github.com/graphql"
USER_AGENT = "profile-assets-generator"
REPO_ROOT = Path(__file__).resolve().parent.parent
RACECAR_ASSET_PATH = REPO_ROOT / "assets" / "racecar.svg"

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
        "stroke": "#262C36",
        "ring": "#E10600",
        "fire": "#E10600",
        "curr_num": "#F0F2F5",
        "side_nums": "#E6EDF3",
        "curr_label": "#E10600",
        "side_labels": "#C9D1D9",
        "dates": "#8B949E",
    },
    "light": {
        "stroke": "#D0D7DE",
        "ring": "#C81E1E",
        "fire": "#C81E1E",
        "curr_num": "#1F2328",
        "side_nums": "#1F2328",
        "curr_label": "#C81E1E",
        "side_labels": "#1F2328",
        "dates": "#656D76",
    },
}

RACECAR_THEMES = {
    "dark": {
        "filename": "github-racecar-dark.svg",
        "border": "#1b1f230a",
        "empty": "#161b22",
        "levels": ["#161b22", "#450a0a", "#7f1d1d", "#b91c1c", "#e10600"],
        "track_bg": "#161b22",
        "track_line": "#262c36",
        "label": "#8b949e",
    },
    "light": {
        "filename": "github-racecar.svg",
        "border": "#1b1f230a",
        "empty": "#ebedf0",
        "levels": ["#ebedf0", "#fecaca", "#f87171", "#dc2626", "#991b1b"],
        "track_bg": "#ebedf0",
        "track_line": "#d0d7de",
        "label": "#57606a",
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
MONO_FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"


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


def graphql(query: str, variables: dict[str, Any], token: str | None) -> dict[str, Any]:
    if not token:
        raise RuntimeError("GITHUB_TOKEN (or PROFILE_TOKEN) is required for GraphQL queries")
    body = json.dumps({"query": query, "variables": variables}).encode()
    headers = {**github_headers(token), "Content-Type": "application/json"}
    payload = json.loads(http(GRAPHQL_URL, data=body, headers=headers))
    if payload.get("errors"):
        messages = "; ".join(e.get("message", "unknown error") for e in payload["errors"])
        raise RuntimeError(f"GraphQL error: {messages}")
    return payload.get("data") or {}


# --------------------------------------------------------------------------- output


def write_if_changed(path: Path, content: str) -> bool:
    """Atomically write `content` to `path` only when it differs. Returns True if written."""
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)
    return True


def validate_svg(svg: str, *, must_contain: list[str] | tuple[str, ...] = ()) -> None:
    head = svg.lstrip()[:200].lower()
    if not (head.startswith("<svg") or head.startswith("<?xml")) or "</svg>" not in svg[-200:].lower():
        raise ValueError("response is not a complete SVG document")
    if "<script" in svg.lower():
        raise ValueError("SVG must not contain <script> tags (stripped by GitHub)")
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


def build_stars(user: str, token: str | None, out: Path, *, mock: bool = False) -> str:
    if mock:
        total, repos = 18, 12
    else:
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


# --------------------------------------------------------------------------- unified GraphQL activity


OVERVIEW_QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    contributionsCollection {
      contributionYears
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


def today_in_timezone(timezone: str) -> dt.date:
    if ZoneInfo is not None:
        try:
            return dt.datetime.now(ZoneInfo(timezone)).date()
        except Exception:  # noqa: BLE001
            pass
    return dt.datetime.now(dt.timezone.utc).date()


def normalize_calendar_levels(calendar: dict[str, Any]) -> dict[str, Any]:
    """Ensure every day has a consistent integer `level` (0..4) and recompute total if needed."""
    counts = [
        int(day.get("contributionCount", 0))
        for week in calendar.get("weeks", [])
        for day in week.get("contributionDays", [])
        if int(day.get("contributionCount", 0)) > 0
    ]
    sorted_counts = sorted(counts)
    n = len(sorted_counts)

    def bucket(count: int) -> int:
        if count <= 0:
            return 0
        if n < 4:
            return min(4, count)
        q1 = sorted_counts[n // 4]
        q2 = sorted_counts[n // 2]
        q3 = sorted_counts[(3 * n) // 4]
        if count <= q1:
            return 1
        if count <= q2:
            return 2
        if count <= q3:
            return 3
        return 4

    total = 0
    for week in calendar.get("weeks", []):
        for day in week.get("contributionDays", []):
            cnt = int(day.get("contributionCount", 0))
            total += cnt
            raw_level = day.get("contributionLevel")
            if raw_level in LEVELS:
                day["level"] = LEVELS[raw_level]
            else:
                day["level"] = bucket(cnt)
    if "totalContributions" not in calendar or calendar["totalContributions"] is None:
        calendar["totalContributions"] = total
    return calendar


def fetch_activity_data(user: str, token: str | None, timezone: str) -> dict[str, Any]:
    """Fetch rolling last-year calendar and full multi-year daily history from GitHub GraphQL."""
    data = graphql(OVERVIEW_QUERY, {"login": user}, token)
    user_data = data.get("user")
    if not user_data:
        raise RuntimeError(f"user {user!r} not found")

    collection = user_data["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    if not calendar.get("weeks"):
        raise RuntimeError("contribution calendar is empty")
    normalize_calendar_levels(calendar)

    created_at = dt.date.fromisoformat(user_data["createdAt"][:10])
    years = sorted(set(int(y) for y in (collection.get("contributionYears") or [])))
    today = today_in_timezone(timezone)
    if not years:
        years = [today.year]

    # Fetch all contribution years in a single batched GraphQL request.
    year_fragments = []
    for year in years:
        start_iso = f"{year}-01-01T00:00:00Z"
        end_iso = f"{year}-12-31T23:59:59Z"
        year_fragments.append(
            f'y{year}: contributionsCollection(from: "{start_iso}", to: "{end_iso}") '
            "{ contributionCalendar { weeks { contributionDays { date contributionCount } } } }"
        )
    history_query = "query($login: String!) { user(login: $login) { " + " ".join(year_fragments) + " } }"
    history_data = (graphql(history_query, {"login": user}, token).get("user")) or {}

    daily_counts: dict[dt.date, int] = {}
    for year in years:
        node = history_data.get(f"y{year}") or {}
        cal = node.get("contributionCalendar") or {}
        for week in cal.get("weeks", []):
            for day in week.get("contributionDays", []):
                d = dt.date.fromisoformat(day["date"])
                if d <= today:
                    cnt = int(day.get("contributionCount", 0))
                    daily_counts[d] = max(daily_counts.get(d, 0), cnt)

    # Merge rolling calendar days as well so the latest day is always present.
    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            d = dt.date.fromisoformat(day["date"])
            if d <= today:
                cnt = int(day.get("contributionCount", 0))
                daily_counts[d] = max(daily_counts.get(d, 0), cnt)

    return {
        "created_at": created_at,
        "today": today,
        "calendar": calendar,
        "daily_counts": daily_counts,
    }


def build_mock_activity(timezone: str) -> dict[str, Any]:
    """Deterministic sample contribution history for local offline verification."""
    today = today_in_timezone(timezone)
    # Start 52 full weeks + current week back (GitHub 53-week calendar grid).
    days_since_sunday = (today.weekday() + 1) % 7
    start_sunday = today - dt.timedelta(days=days_since_sunday + 52 * 7)

    daily_counts: dict[dt.date, int] = {}
    weeks: list[dict[str, Any]] = []
    cur = start_sunday
    idx = 0
    while cur <= today:
        week_days = []
        for wd in range(7):
            if cur > today:
                break
            # Deterministic pattern with a realistic recent streak and periodic bursts.
            days_ago = (today - cur).days
            if days_ago <= 5:
                cnt = 6 + (days_ago % 4) * 3
            elif (idx * 17 + wd * 11) % 13 == 0:
                cnt = 1 + ((idx + wd) % 9)
            elif (idx * 7 + wd * 3) % 19 == 0:
                cnt = 4 + (idx % 12)
            else:
                cnt = 0
            daily_counts[cur] = cnt
            week_days.append(
                {
                    "date": cur.isoformat(),
                    "weekday": wd,
                    "contributionCount": cnt,
                }
            )
            cur += dt.timedelta(days=1)
        weeks.append({"contributionDays": week_days})
        idx += 1

    # Add an earlier 9-day streak to test longest vs current streak formatting.
    earliest = start_sunday - dt.timedelta(days=120)
    for offset in range(9):
        daily_counts[earliest + dt.timedelta(days=offset)] = 3 + (offset % 5)

    calendar = normalize_calendar_levels({"weeks": weeks})
    return {
        "created_at": dt.date(2023, 9, 22),
        "today": today,
        "calendar": calendar,
        "daily_counts": daily_counts,
    }


# --------------------------------------------------------------------------- contribution calendar


def render_calendar_svg(calendar: dict[str, Any], theme: str) -> str:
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
            level = int(day.get("level", LEVELS.get(day.get("contributionLevel", "NONE"), 0)))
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


def build_contributions(activity: dict[str, Any], out: Path) -> str:
    calendar = activity["calendar"]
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


# --------------------------------------------------------------------------- streak (self-hosted)


def format_date_short(d: dt.date, *, include_year: bool = False) -> str:
    if include_year:
        return f"{d.strftime('%b')} {d.day}, {d.year}"
    return f"{d.strftime('%b')} {d.day}"


def format_date_range(start: dt.date | None, end: dt.date | None, *, current_year: int) -> str:
    if start is None or end is None:
        return "No active streak"
    if start == end:
        return format_date_short(start, include_year=(start.year != current_year))
    show_year = start.year != current_year or end.year != current_year
    return f"{format_date_short(start, include_year=show_year)} - {format_date_short(end, include_year=show_year)}"


def compute_streak_stats(activity: dict[str, Any]) -> dict[str, Any]:
    """Compute all-time total, current streak, and longest streak from daily counts."""
    daily_counts: dict[dt.date, int] = activity["daily_counts"]
    today: dt.date = activity["today"]
    created_at: dt.date = activity["created_at"]

    active_days = sorted(d for d, c in daily_counts.items() if c > 0 and d <= today)
    total = sum(c for d, c in daily_counts.items() if c > 0 and d <= today)
    first_date = min(created_at, active_days[0]) if active_days else created_at

    # Longest streak scan.
    longest_len = 0
    longest_start: dt.date | None = None
    longest_end: dt.date | None = None
    run_len = 0
    run_start: dt.date | None = None
    prev_day: dt.date | None = None
    for d in active_days:
        if prev_day is not None and (d - prev_day).days == 1:
            run_len += 1
        else:
            run_len = 1
            run_start = d
        if run_len >= longest_len:
            longest_len = run_len
            longest_start = run_start
            longest_end = d
        prev_day = d

    # Current streak: anchor on today if active, otherwise yesterday (grace window before first commit today).
    yesterday = today - dt.timedelta(days=1)
    if daily_counts.get(today, 0) > 0:
        anchor: dt.date | None = today
    elif daily_counts.get(yesterday, 0) > 0:
        anchor = yesterday
    else:
        anchor = None

    curr_len = 0
    curr_start: dt.date | None = None
    curr_end: dt.date | None = anchor
    cursor = anchor
    while cursor is not None and daily_counts.get(cursor, 0) > 0:
        curr_len += 1
        curr_start = cursor
        cursor -= dt.timedelta(days=1)

    return {
        "total": total,
        "first_date": first_date,
        "today": today,
        "current_length": curr_len,
        "current_start": curr_start,
        "current_end": curr_end,
        "longest_length": longest_len,
        "longest_start": longest_start,
        "longest_end": longest_end,
    }


def render_streak_svg(stats: dict[str, Any], theme: str) -> str:
    """Render a self-hosted F1 telemetry streak card matching the README layout."""
    c = STREAK_THEMES[theme]
    total_str = f"{stats['total']:,}"
    total_range = f"{format_date_short(stats['first_date'], include_year=True)} - Present"
    curr_str = f"{stats['current_length']:,}"
    curr_range = format_date_range(stats["current_start"], stats["current_end"], current_year=stats["today"].year)
    long_str = f"{stats['longest_length']:,}"
    long_range = format_date_range(stats["longest_start"], stats["longest_end"], current_year=stats["today"].year)

    summary = (
        f"Total Contributions: {total_str} ({total_range}), "
        f"Current Streak: {curr_str} days ({curr_range}), "
        f"Longest Streak: {long_str} days ({long_range})"
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-label="{escape(summary)}">
  <title>{escape(summary)}</title>
  <style>
    .num {{ font-family: {FONT}; font-size: 28px; font-weight: 700; }}
    .label {{ font-family: {FONT}; font-size: 14px; font-weight: 500; }}
    .curr-label {{ font-family: {FONT}; font-size: 14px; font-weight: 700; }}
    .date {{ font-family: {FONT}; font-size: 12px; font-weight: 400; }}
  </style>

  <!-- Vertical dividers -->
  <line x1="165" y1="28" x2="165" y2="170" stroke="{c['stroke']}" stroke-width="1"/>
  <line x1="330" y1="28" x2="330" y2="170" stroke="{c['stroke']}" stroke-width="1"/>

  <!-- Left: Total Contributions -->
  <g transform="translate(82.5, 0)" text-anchor="middle">
    <text x="0" y="76" class="num" fill="{c['side_nums']}">{escape(total_str)}</text>
    <text x="0" y="108" class="label" fill="{c['side_labels']}">Total Contributions</text>
    <text x="0" y="136" class="date" fill="{c['dates']}">{escape(total_range)}</text>
  </g>

  <!-- Center: Current Streak -->
  <g transform="translate(247.5, 0)" text-anchor="middle">
    <defs>
      <mask id="ring-gap-{theme}">
        <rect x="-50" y="0" width="100" height="130" fill="#ffffff"/>
        <circle cx="0" cy="31" r="14" fill="#000000"/>
      </mask>
    </defs>
    <circle cx="0" cy="71" r="40" fill="none" stroke="{c['ring']}" stroke-width="5" mask="url(#ring-gap-{theme})"/>
    <!-- Flame mark -->
    <g transform="translate(-12, 18)">
      <path d="M12.3 1.8c.2 2.4-.9 4.5-2.7 6.1C7.5 9.8 6 11.7 6 14.3a6 6 0 0 0 12 0c0-3.8-2.4-7-5.7-12.5Zm-.3 15.7a2.5 2.5 0 0 1-2.5-2.5c0-1.1.7-2 1.8-2.9.6-.5 1.1-1.1 1.4-1.8 1.1 1.6 1.8 3.1 1.8 4.7a2.5 2.5 0 0 1-2.5 2.5Z" fill="{c['fire']}"/>
    </g>
    <text x="0" y="81" class="num" fill="{c['curr_num']}">{escape(curr_str)}</text>
    <text x="0" y="145" class="curr-label" fill="{c['curr_label']}">Current Streak</text>
    <text x="0" y="171" class="date" fill="{c['dates']}">{escape(curr_range)}</text>
  </g>

  <!-- Right: Longest Streak -->
  <g transform="translate(412.5, 0)" text-anchor="middle">
    <text x="0" y="76" class="num" fill="{c['side_nums']}">{escape(long_str)}</text>
    <text x="0" y="108" class="label" fill="{c['side_labels']}">Longest Streak</text>
    <text x="0" y="136" class="date" fill="{c['dates']}">{escape(long_range)}</text>
  </g>
</svg>
'''


def build_streak(activity: dict[str, Any], out: Path) -> str:
    stats = compute_streak_stats(activity)
    changed = []
    for theme in STREAK_THEMES:
        svg = render_streak_svg(stats, theme)
        validate_svg(svg, must_contain=["Current Streak", "Longest Streak", "Total Contributions"])
        if write_if_changed(out / f"streak-{theme}.svg", svg):
            changed.append(theme)
    return (
        f"current streak {stats['current_length']}, longest streak {stats['longest_length']}, "
        f"total {stats['total']} ({'updated: ' + ', '.join(changed) if changed else 'unchanged'})"
    )


# --------------------------------------------------------------------------- race car contribution graph


def load_racecar_group() -> str:
    """Extract the inline <g id="f1-car">...</g> sprite from assets/racecar.svg."""
    if RACECAR_ASSET_PATH.exists():
        raw = RACECAR_ASSET_PATH.read_text(encoding="utf-8")
        match = re.search(r"(<g\s+id=\"f1-car\"[\s\S]*?</g>)\s*</svg>", raw)
        if match:
            return match.group(1)
    # Minimal inline fallback if assets/racecar.svg is unavailable.
    return (
        '<g id="f1-car">'
        '<rect x="-9" y="-6.5" width="4.5" height="2.4" rx="0.8" fill="#11151B"/>'
        '<rect x="-9" y="4.1" width="4.5" height="2.4" rx="0.8" fill="#11151B"/>'
        '<rect x="4.5" y="-6.2" width="4.2" height="2.2" rx="0.8" fill="#11151B"/>'
        '<rect x="4.5" y="4.0" width="4.2" height="2.2" rx="0.8" fill="#11151B"/>'
        '<path d="M-11 -2 L11 -1 L12.5 0 L11 1 L-11 2 Z" fill="#E10600"/>'
        '<rect x="-12.8" y="-5.2" width="2.2" height="10.4" rx="0.6" fill="#161B22"/>'
        '<ellipse cx="-1" cy="0" rx="2.8" ry="1.3" fill="#0B0D10"/>'
        '<circle cx="-1.5" cy="0" r="1" fill="#F0F2F5"/>'
        "</g>"
    )


def shortest_grid_path(
    start: tuple[int, int],
    targets: set[tuple[int, int]],
    cols: int,
    rows: int,
) -> list[tuple[int, int]]:
    """BFS from `start` to the nearest cell in `targets` on the (cols x rows) grid."""
    if start in targets:
        return [start]
    queue = deque([start])
    parent: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    # Prefer sweeping left-to-right and top-to-bottom for a natural racing line.
    directions = ((1, 0), (0, 1), (0, -1), (-1, 0))
    found: tuple[int, int] | None = None
    while queue:
        cx, cy = queue.popleft()
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < cols and 0 <= ny < rows and (nx, ny) not in parent:
                parent[(nx, ny)] = (cx, cy)
                if (nx, ny) in targets:
                    found = (nx, ny)
                    break
                queue.append((nx, ny))
        if found is not None:
            break
    if found is None:
        return [start]
    path: list[tuple[int, int]] = []
    node: tuple[int, int] | None = found
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path


def compute_race_path(grid_levels: dict[tuple[int, int], int], cols: int, rows: int) -> list[tuple[int, int]]:
    """Compute a 4-connected racing line visiting every non-empty contribution cell."""
    remaining = {pos for pos, lvl in grid_levels.items() if lvl > 0}
    if not remaining:
        # Demo lap if no active commits exist.
        return [(x, 3) for x in range(cols)]

    # Start on the left edge aligned with the earliest active cell's row.
    first_target = min(remaining, key=lambda p: (p[0], p[1]))
    current = (0, first_target[1])
    path: list[tuple[int, int]] = [current]
    remaining.discard(current)

    while remaining:
        segment = shortest_grid_path(current, remaining, cols, rows)
        for step in segment[1:]:
            path.append(step)
            remaining.discard(step)
        current = path[-1]

    # Finish smoothly to the right edge of the track.
    if current[0] < cols - 1:
        for x in range(current[0] + 1, cols):
            path.append((x, current[1]))
    return path


def dir_to_angle(dx: int, dy: int) -> int:
    if dx > 0:
        return 0
    if dx < 0:
        return 180
    if dy > 0:
        return 90
    return -90


def unwrap_angle(prev_angle: int, target_angle: int) -> int:
    """Return an equivalent angle closest to `prev_angle` so turns never spin 270°."""
    delta = ((target_angle - prev_angle + 180) % 360) - 180
    return prev_angle + delta


def build_car_keyframes(path: list[tuple[int, int]], pitch: int, offset: int) -> str:
    """Generate compact pure-CSS @keyframes moving and rotating the car along `path`."""
    total_steps = max(len(path) - 1, 1)

    # Compress collinear runs into corner waypoints to keep the SVG small and smooth.
    waypoints: list[tuple[int, tuple[int, int], int]] = []  # (step_idx, (c, r), out_angle)
    cum_angle = 0
    for i in range(len(path)):
        if i < len(path) - 1:
            dx = path[i + 1][0] - path[i][0]
            dy = path[i + 1][1] - path[i][1]
            raw_angle = dir_to_angle(dx, dy)
            next_angle = raw_angle if i == 0 else unwrap_angle(cum_angle, raw_angle)
        else:
            next_angle = cum_angle

        if i == 0:
            cum_angle = next_angle
            waypoints.append((i, path[i], cum_angle))
        elif i == len(path) - 1:
            waypoints.append((i, path[i], cum_angle))
        else:
            if next_angle != cum_angle:
                # Emit arrival at corner with incoming heading, then immediate rotation to outgoing heading.
                waypoints.append((i, path[i], cum_angle))
                cum_angle = next_angle
                waypoints.append((i, path[i], cum_angle))

    # Map steps onto 0%..97% of the loop, leaving 97%..100% for a clean pit-lane fade reset.
    run_span = 97.0
    frames: list[str] = []
    last_pct = -1.0
    for idx, (step_i, (col, row), angle) in enumerate(waypoints):
        cx = col * pitch + offset
        cy = row * pitch + offset
        pct = (step_i / total_steps) * run_span
        # If this is the post-turn rotation frame at the same corner, nudge by +0.06%.
        if pct <= last_pct:
            pct = min(run_span, last_pct + 0.06)
        last_pct = pct
        opacity = "0" if idx == 0 else "1"
        if idx == 0:
            frames.append(
                f"0%{{transform:translate({cx}px,{cy}px) rotate({angle}deg) scale(0.88);opacity:0}}"
                f"0.8%{{transform:translate({cx}px,{cy}px) rotate({angle}deg) scale(0.88);opacity:1}}"
            )
            last_pct = 0.8
        else:
            frames.append(
                f"{pct:.2f}%{{transform:translate({cx}px,{cy}px) rotate({angle}deg) scale(0.88);opacity:{opacity}}}"
            )

    end_col, end_row = path[-1]
    ex, ey = end_col * pitch + offset, end_row * pitch + offset
    frames.append(
        f"98.8%{{transform:translate({ex}px,{ey}px) rotate({cum_angle}deg) scale(0.88);opacity:0}}"
        f"100%{{transform:translate({path[0][0] * pitch + offset}px,{path[0][1] * pitch + offset}px) "
        f"rotate({waypoints[0][2]}deg) scale(0.88);opacity:0}}"
    )
    return "@keyframes car-drive{" + "".join(frames) + "}"


def render_racecar_svg(calendar: dict[str, Any], theme: str) -> str:
    """Render a GitHub-safe pure SVG + CSS animated F1 race car eating contribution squares."""
    t = RACECAR_THEMES[theme]
    weeks = calendar["weeks"]
    cols = len(weeks)
    rows = 7
    cell = 12
    pitch = 16
    cell_center = cell // 2

    grid_levels: dict[tuple[int, int], int] = {}
    for col, week in enumerate(weeks):
        for day in week["contributionDays"]:
            row = int(day["weekday"])
            lvl = int(day.get("level", LEVELS.get(day.get("contributionLevel", "NONE"), 0)))
            grid_levels[(col, row)] = lvl

    path = compute_race_path(grid_levels, cols, rows)
    total_steps = max(len(path) - 1, 1)
    # Aim for brisk F1 pacing (~110ms/step, clamped to 14s..32s).
    duration_ms = max(14000, min(32000, total_steps * 110))
    run_span = 97.0

    # Record first step at which each active commit cell is eaten.
    eaten_step: dict[tuple[int, int], int] = {}
    for step_i, pos in enumerate(path):
        if grid_levels.get(pos, 0) > 0 and pos not in eaten_step:
            eaten_step[pos] = step_i

    css_parts = [
        (
            f":root{{--cb:{t['border']};--ce:{t['empty']};"
            f"--c0:{t['levels'][0]};--c1:{t['levels'][1]};--c2:{t['levels'][2]};"
            f"--c3:{t['levels'][3]};--c4:{t['levels'][4]}}}"
        ),
        (
            f".c{{shape-rendering:geometricPrecision;fill:var(--ce);stroke-width:1px;"
            f"stroke:var(--cb);width:{cell}px;height:{cell}px}}"
        ),
        f".car{{animation:car-drive {duration_ms}ms linear infinite;will-change:transform}}",
        build_car_keyframes(path, pitch, cell_center),
    ]

    # Build grid cell rects + per-active-cell eat keyframes.
    rect_parts: list[str] = []
    tier_counts = {1: 0, 2: 0, 3: 0, 4: 0}
    cell_idx = 0
    for col in range(cols):
        for row in range(rows):
            lvl = grid_levels.get((col, row), 0)
            x = col * pitch
            y = row * pitch
            if lvl > 0 and (col, row) in eaten_step:
                tier_counts[lvl] += 1
                eat_pct = max(0.85, (eaten_step[(col, row)] / total_steps) * run_span)
                pre_pct = max(0.0, eat_pct - 0.15)
                cname = f"e{cell_idx}"
                cell_idx += 1
                css_parts.append(
                    f"@keyframes {cname}{{0%,{pre_pct:.2f}%{{fill:var(--c{lvl})}}"
                    f"{eat_pct:.2f}%,98.8%{{fill:var(--ce)}}100%{{fill:var(--c{lvl})}}}}"
                    f".{cname}{{fill:var(--c{lvl});animation:{cname} {duration_ms}ms linear infinite}}"
                )
                rect_parts.append(f'<rect class="c {cname}" x="{x}" y="{y}" rx="2" ry="2"/>')
            else:
                rect_parts.append(f'<rect class="c" x="{x}" y="{y}" rx="2" ry="2"/>')

    # Bottom tiered progress bar (mirrors the contribution-tier bar below the grid).
    bar_w = cols * pitch - (pitch - cell)
    bar_y = rows * pitch + 18
    total_active = sum(tier_counts.values())
    bar_segments: list[str] = [
        f'<rect x="0" y="{bar_y}" width="{bar_w}" height="10" rx="2" fill="{t["track_bg"]}"/>'
    ]
    if total_active > 0:
        cursor_x = 0.0
        for lvl in (1, 2, 3, 4):
            seg_w = (tier_counts[lvl] / total_active) * bar_w
            if seg_w > 0.2:
                bar_segments.append(
                    f'<rect x="{cursor_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="10" fill="var(--c{lvl})"/>'
                )
                cursor_x += seg_w
        css_parts.append(
            f"@keyframes bar-fill{{0%{{transform:scaleX(0)}}97%{{transform:scaleX(1)}}"
            f"98.8%{{transform:scaleX(1);opacity:1}}99.5%{{transform:scaleX(1);opacity:0}}"
            f"100%{{transform:scaleX(0);opacity:0}}}}"
            f".bar-clip{{transform-origin:0px {bar_y}px;animation:bar-fill {duration_ms}ms linear infinite}}"
        )
        progress_group = (
            f'<defs><clipPath id="bar-mask-{theme}">'
            f'<rect class="bar-clip" x="0" y="{bar_y}" width="{bar_w}" height="10" rx="2"/>'
            f"</clipPath></defs>\n"
            f'<rect x="0" y="{bar_y}" width="{bar_w}" height="10" rx="2" fill="{t["track_bg"]}"/>\n'
            f'<g clip-path="url(#bar-mask-{theme})">' + "".join(bar_segments[1:]) + "</g>"
        )
    else:
        progress_group = bar_segments[0]

    # Telemetry lap progress indicator line beneath the tier bar.
    lap_y = bar_y + 22
    css_parts.append(
        f"@keyframes lap-dot{{0%{{transform:translateX(0px)}}97%{{transform:translateX({bar_w - 28}px)}}"
        f"100%{{transform:translateX(0px)}}}}"
        f".lap-dot{{animation:lap-dot {duration_ms}ms linear infinite}}"
    )
    lap_indicator = (
        f'<line x1="0" y1="{lap_y}" x2="{bar_w}" y2="{lap_y}" stroke="{t["track_line"]}" stroke-width="1.5" stroke-linecap="round"/>\n'
        f'<rect class="lap-dot" x="0" y="{lap_y - 1.5}" width="28" height="3" rx="1.5" fill="#E10600"/>'
    )

    # Month labels (top) and weekday labels (left), matching the contribution calendar.
    text_style = f'fill="{t["label"]}" font-family="{FONT}" font-size="11"'
    label_parts: list[str] = []
    last_month, last_x = None, -100
    for i, week in enumerate(weeks):
        days = week["contributionDays"]
        if not days:
            continue
        first = dt.date.fromisoformat(days[0]["date"])
        if first.month != last_month:
            lx = i * pitch
            if lx - last_x >= 3 * pitch and i < len(weeks) - 2:
                label_parts.append(f'<text x="{lx}" y="-11" {text_style}>{first.strftime("%b")}</text>')
                last_x = lx
            last_month = first.month

    for row, day_label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        label_parts.append(f'<text x="-34" y="{row * pitch + cell - 2}" {text_style}>{day_label}</text>')

    car_sprite = load_racecar_group()
    total_contribs = int(calendar["totalContributions"])
    summary = f"{total_contribs:,} contribution{'s' if total_contribs != 1 else ''} in the last year"
    footer_y = lap_y + 22
    label_parts.append(f'<text x="0" y="{footer_y}" {text_style}>{escape(summary)}</text>')

    # Legend (right-aligned beneath lap indicator).
    leg_cell, leg_step = 10, 13
    leg_more_x = bar_w
    leg_start_x = leg_more_x - 30 - 5 * leg_step
    label_parts.append(
        f'<text x="{leg_start_x - 6}" y="{footer_y}" text-anchor="end" {text_style}>Less</text>'
    )
    for lvl, color in enumerate(t["levels"]):
        label_parts.append(
            f'<rect x="{leg_start_x + lvl * leg_step}" y="{footer_y - leg_cell + 1}" '
            f'width="{leg_cell}" height="{leg_cell}" rx="2" fill="{color}"/>'
        )
    label_parts.append(
        f'<text x="{leg_more_x}" y="{footer_y}" text-anchor="end" {text_style}>More</text>'
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-40 -30 908 214" width="908" height="214" '
        f'role="img" aria-label="{escape(summary)}">\n'
        f"<title>{escape(summary)}</title>\n"
        f"<style>{''.join(css_parts)}</style>\n"
        f'<g class="labels">\n' + "\n".join(label_parts) + "\n</g>\n"
        f'<g class="grid">\n' + "\n".join(rect_parts) + "\n</g>\n"
        f'<g class="car">{car_sprite}</g>\n'
        f"{progress_group}\n"
        f"{lap_indicator}\n"
        f"</svg>\n"
    )


def build_racecar(activity: dict[str, Any], out: Path) -> str:
    calendar = activity["calendar"]
    changed = []
    for theme, cfg in RACECAR_THEMES.items():
        svg = render_racecar_svg(calendar, theme)
        validate_svg(svg, must_contain=['id="f1-car"', "@keyframes car-drive"])
        if write_if_changed(out / cfg["filename"], svg):
            changed.append(theme)
    return (
        f"race car graph for {calendar['totalContributions']} contributions "
        f"({'updated: ' + ', '.join(changed) if changed else 'unchanged'})"
    )


# --------------------------------------------------------------------------- main


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--user", required=True, help="GitHub username")
    parser.add_argument("--out", required=True, type=Path, help="output directory")
    parser.add_argument("--timezone", default="UTC", help="IANA timezone used for streak day boundaries")
    parser.add_argument(
        "--only",
        nargs="*",
        choices=["stars", "contributions", "streak", "racecar"],
        help="run a subset of components",
    )
    parser.add_argument(
        "--mock",
        action="store_true",
        help="use deterministic sample contribution data instead of calling the GitHub API",
    )
    args = parser.parse_args()

    # Prefer PROFILE_TOKEN (optional PAT for private contributions) over default GITHUB_TOKEN.
    token = os.environ.get("PROFILE_TOKEN") or os.environ.get("GITHUB_TOKEN") or None
    args.out.mkdir(parents=True, exist_ok=True)

    activity_cache: dict[str, Any] = {}

    def get_activity() -> dict[str, Any]:
        if "data" not in activity_cache:
            if args.mock:
                activity_cache["data"] = build_mock_activity(args.timezone)
            else:
                activity_cache["data"] = fetch_activity_data(args.user, token, args.timezone)
        return activity_cache["data"]

    components: dict[str, Callable[[], str]] = {
        "stars": lambda: build_stars(args.user, token, args.out, mock=args.mock),
        "contributions": lambda: build_contributions(get_activity(), args.out),
        "streak": lambda: build_streak(get_activity(), args.out),
        "racecar": lambda: build_racecar(get_activity(), args.out),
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
