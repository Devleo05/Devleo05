<p align="center">
  <img src="./assets/hero-telemetry.svg" alt="Dev Baliga — Full Stack Developer | Building AI-Driven Products" width="100%"/>
</p>

<p align="center">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=Devleo05&color=E10600&style=flat-square&label=PROFILE+VIEWS"/>
  <a href="https://github.com/Devleo05?tab=repositories"><img alt="Total stars across public repositories" src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FDevleo05%2FDevleo05%2Foutput%2Fstars.json&style=flat-square&logo=github"/></a>
  <a href="https://github.com/Devleo05?tab=followers"><img alt="GitHub followers" src="https://img.shields.io/github/followers/Devleo05?color=262C36&labelColor=161B22&style=flat-square&logo=github&label=FOLLOWERS"/></a>
</p>

<p align="center">
  <a href="https://linkedin.com/in/dev-baliga"><img alt="LinkedIn" src="https://img.shields.io/badge/LINKEDIN-161B22?style=flat-square&logo=linkedin&logoColor=E6EDF3"/></a>
  <a href="mailto:devbaliga75@gmail.com"><img alt="Email" src="https://img.shields.io/badge/EMAIL-161B22?style=flat-square&logo=gmail&logoColor=E6EDF3"/></a>
  <a href="https://github.com/Devleo05"><img alt="GitHub" src="https://img.shields.io/badge/GITHUB-161B22?style=flat-square&logo=github&logoColor=E6EDF3"/></a>
</p>

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`01 // BRIEF`</sub>

## About

I'm an IT undergrad who ended up spending most of my free time building full-stack products instead of just studying for them. My stack of choice is React/Next.js on the front, Node/Express and FastAPI on the back, with MongoDB or Postgres depending on the project.

Lately I've been drawn to problems where the interesting part is the logic, not just the UI — forecasting income volatility for gig workers, matching candidates to startups using their actual GitHub activity, or getting a symptom-checker to work across three languages. I like projects that force me to think about the backend architecture as much as the frontend polish.

Two internships (Scholar Rank AI, VRNEX) taught me what "production-ready" actually means beyond a working demo — code reviews, real bug counts, and stuff that has to survive contact with real users.

| Sector | Open To |
|:---|:---|
| `S1` | Full Stack Engineering roles (SDE-1 / Internship) |
| `S2` | AI-adjacent product engineering work |
| `S3` | Hackathons and solid open-source collabs |

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`02 // SPECIFICATIONS`</sub>

## Tech Stack

| Layer | Stack |
|:---|:---|
| **Languages** | [![Languages](https://skillicons.dev/icons?i=js,py,html,css&theme=dark)](https://skillicons.dev) |
| **Frontend** | [![Frontend](https://skillicons.dev/icons?i=react,nextjs&theme=dark)](https://skillicons.dev) |
| **Backend & Data** | [![Backend](https://skillicons.dev/icons?i=nodejs,express,fastapi,mongodb,postgresql&theme=dark)](https://skillicons.dev) |
| **Tooling & Ops** | [![DevOps](https://skillicons.dev/icons?i=git,github,docker,azure,jenkins&theme=dark)](https://skillicons.dev) |

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`03 // APPLIED SYSTEMS`</sub>

## Applied AI/ML

Not claiming deep ML research chops here — this is the applied, "make the product smarter" kind of AI work:

- **Multilingual symptom triage (Telemedicine):** entropy-driven questioning across Hindi, Punjabi, and English, hitting 93.3% Top-3 accuracy across 15 clinical test cases.
- **Candidate–startup matching (coldstart.ai):** GitHub-derived competency scoring run through NVIDIA Gemma, normalized 0–10 against skill overlap, stack fit, industry, and location.
- **Forecasting (FinPilot):** 15-day income forecasting using trend + weekday seasonality + Coefficient of Variation, evaluated with MAE/RMSE — more statistical modeling than deep learning, but it's the backbone of the product's "intelligence."

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`04 // SELECTED BUILDS`</sub>

## Featured Projects

<details>
<summary><b>01 · FinPilot — Financial Intelligence for Gig Workers</b></summary>
<br/>

A full-stack platform helping gig workers make sense of irregular income and make safer investment calls, built across React, Express, FastAPI, and MongoDB, trained on 180 days of transaction data.

| Parameter | Specification |
|:---|:---|
| **Stack** | React, Node.js, Python (FastAPI), MongoDB |
| **Core feature** | Adaptive 15-day income forecasting + volatility intelligence (MAE/RMSE evaluated) |
| **Decision engine** | 3 backend services synthesizing 5 weighted health factors — income risk, liquidity, debt — into investment eligibility, with dual fallbacks |
| **Repository** | [View on GitHub](https://github.com/Devleo05) |

The forecasting piece was the fun part — combining trend, weekday seasonality, and CV analysis to actually predict something useful for someone whose income doesn't look like a regular paycheck.

</details>

<details>
<summary><b>02 · coldstart.ai — Career Intelligence Platform</b></summary>
<br/>

An AI-powered platform that connects a candidate's "Career DNA" with startups via multi-agent automation — built for a hackathon, designed to actually work end-to-end.

| Parameter | Specification |
|:---|:---|
| **Stack** | React, Node.js, MongoDB, GitHub API |
| **Data model** | 7-collection MongoDB schema merging candidate DNA with GitHub-derived competency insights |
| **Matching engine** | Express-orchestrated agent services + NVIDIA Gemma, scoring opportunities 0–10 across skill overlap, stack, industry, location, and experience |
| **Repository** | [View on GitHub](https://github.com/Devleo05) |

</details>

<details>
<summary><b>03 · Telemedicine — Multilingual Rural Health Platform</b></summary>
<br/>

A telemedicine platform built for accessibility across language barriers, with four role-based workflows and native-language ML triaging baked into the patient flow.

| Parameter | Specification |
|:---|:---|
| **Stack** | React, Next.js, JavaScript, REST APIs, MongoDB |
| **ML triage** | Native Hindi/Punjabi/English pipelines, automated language routing, 93.3% Top-3 accuracy across 15 clinical cases |
| **Backend** | JWT role authorization, MongoDB persistence, JSON fallback architecture, ~180ms p95 latency |
| **Repository** | [View on GitHub](https://github.com/Devleo05) |

</details>

<!-- 
---
## Experience

<table>
<tr>
<td width="120" align="center"><b>MAY 2025<br/>—<br/>SEPT 2025</b></td>
<td>

**Front End Developer Intern** · Scholar Rank AI

Built and shipped UI for the Ashna AI platform, working across React and modern JS in an agile team setup.

- Developed 8+ responsive, reusable React components for the Ashna AI site, improving page load performance by ~25%
- Led 30+ code reviews, static analysis passes, and debugging sessions in a Git-based workflow

![React](https://img.shields.io/badge/React-161B22?style=flat-square&logo=react&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-161B22?style=flat-square&logo=javascript&logoColor=white)
![REST%20APIs](https://img.shields.io/badge/REST%20APIs-161B22?style=flat-square&logoColor=white)

</td>
</tr>

<tr>
<td width="120" align="center"><b>MAY 2024<br/>—<br/>SEPT 2024</b></td>
<td> 

**Software Development Intern** · VRNEX

Worked on Saarthi, a multilingual platform combining chatbot and audiobook delivery for accessibility-focused users.

- Engineered 8+ core features for Saarthi using JavaScript and API-driven architecture
- Resolved 16+ production bugs across the SDLC, helping ship it to production — earned a Letter of Appreciation for the work

![JavaScript](https://img.shields.io/badge/JavaScript-161B22?style=flat-square&logo=javascript&logoColor=white)
![APIs](https://img.shields.io/badge/APIs-161B22?style=flat-square&logoColor=white)
![Software%20Development](https://img.shields.io/badge/Software%20Development-161B22?style=flat-square&logoColor=white)

</td>
</tr>

<tr>
<td width="120" align="center"><b>2025<br/>—<br/>2026</b></td>
<td>

**Committee Member** · Emfinity, KJSSE

</td>
</tr>

<tr>
<td width="120" align="center"><b>2024<br/>—<br/>2025</b></td>
<td>

**Committee Member** · ISTE, KJSSE

</td>
</tr>
</table>
-->

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`05 // LIVE TELEMETRY`</sub>

## GitHub Activity

<!-- Assets below are regenerated by .github/workflows/profile-assets.yml and published to the `output` branch. -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Devleo05/Devleo05/output/streak-dark.svg"/>
    <img alt="Total contributions, current streak and longest streak" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/streak-light.svg"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Devleo05/Devleo05/output/contributions-dark.svg"/>
    <img alt="Contribution calendar for the last year" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/contributions-light.svg"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-racecar-dark.svg"/>
    <img alt="F1 race car animation eating the contribution graph" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-racecar.svg"/>
  </picture>
</p>

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`06 // ACTIVE DEVELOPMENT`</sub>

## Current Focus

```yaml
current_focus:
  learning:
    - "Cloud fundamentals — AWS/Azure basics, since Jenkins + Docker only gets you so far"
    - "Systems design patterns for scaling the backend side of side projects"
    - "Testing discipline — Vitest and StrykerJS mutation testing"

  building:
    - "Iterating on FinPilot's forecasting accuracy and the decision engine"
    - "Refining coldstart.ai's matching logic and agent orchestration"
    - "Small full-stack tools with React, Node, and FastAPI"

  open_to:
    - "Full Stack Engineering roles (SDE-1 / Intern)"
    - "AI-adjacent product engineering work"
    - "Hackathon teams with a real problem to solve"
```

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`07 // CHANNELS`</sub>

## Coding Profiles & Connect

[LeetCode](https://leetcode.com) · [Codolio](https://codolio.com/profile/D3v1e0) · [devbaliga75@gmail.com](mailto:devbaliga75@gmail.com) · [linkedin.com/in/dev-baliga](https://linkedin.com/in/dev-baliga) · [github.com/Devleo05](https://github.com/Devleo05)

<br/>

<p align="center">
  <img src="./assets/footer-telemetry.svg" alt="The best engineers are not those who write the most code, but those who solve the hardest problems with the least." width="100%"/>
</p>

<p align="center">
  <sub>Circuit vectors via <a href="https://github.com/f1db/f1-circuits-svg">f1db/f1-circuits-svg</a> (CC BY 4.0) · Icons via <a href="https://github.com/tabler/tabler-icons">Tabler Icons</a> (MIT) · <a href="./assets/LICENSES.md">Asset Licences</a></sub>
</p>
