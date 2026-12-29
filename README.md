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

Lately I've been drawn to problems where the interesting part is the logic, not just the UI — forecasting income volatility for gig workers, coordinating dual-plan health insurance benefits with agentic OCR pipelines, getting native-language symptom triage to work across three scripts, or enforcing atomic workflows in operational tools. I like projects that force me to think about backend architecture and reliability as much as frontend polish.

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
| **Languages** | [![Languages](https://skillicons.dev/icons?i=js,ts,py,html,css&theme=dark)](https://skillicons.dev) |
| **Frontend** | [![Frontend](https://skillicons.dev/icons?i=react,nextjs,vite&theme=dark)](https://skillicons.dev) |
| **Backend & Data** | [![Backend](https://skillicons.dev/icons?i=nodejs,express,fastapi,mongodb,postgresql&theme=dark)](https://skillicons.dev) |
| **Tooling & Ops** | [![DevOps](https://skillicons.dev/icons?i=git,github,docker,azure,jenkins&theme=dark)](https://skillicons.dev) |

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`03 // APPLIED SYSTEMS`</sub>

## Applied AI/ML

Not claiming deep ML research chops here — this is the applied, "make the product smarter" kind of AI work:

- **Financial forecasting & decision support (Finspire):** 15-day trend + weekday-seasonality forecasting and CV volatility classification (lifting macro-F1 from 0.32 to 0.60), paired with a fail-closed investment-readiness engine verified across 1,914 cases (cutting simulated forced liquidation from 3.4% to 1.1%).
- **Agentic benefits coordination (clairo):** bounded Python orchestrator with typed insurer tools, PyMuPDF/Tesseract OCR, deterministic integer-paise COB math, idempotent claim ledger, and human-in-the-loop checkpoints (91 cross-OS automated checks).
- **Multilingual symptom triage (Telemedicine — Nabha Model):** native English, Hindi, and Punjabi XGBoost/HistGradientBoosting pipelines with Shannon-entropy questioning, hitting 93.3% Top-3 accuracy across 15 clinical cases (accepted at ICTEAH 2026, slated for Taylor & Francis 2027).
- **Candidate–startup matching (coldstart.ai):** multi-agent Career DNA, GitHub competency analysis, opportunity scoring, and personalized outreach powered by Google Gemma 3 27B via the NVIDIA API.

<img src="./assets/divider-telemetry.svg" alt="" width="100%"/>

<sub>`04 // SELECTED BUILDS`</sub>

## Featured Projects

<p align="center">
  <img src="./assets/builds-grid.svg" alt="Selected Builds Grid Classification: P1 Finspire, P2 clairo, P3 Telemedicine (Nabha Model), P4 coldstart.ai, P5 DwellOps, P6 rskd" width="100%"/>
</p>

<details>
<summary><b>01 · Finspire — Adaptive Financial Intelligence for Gig Workers</b></summary>
<br/>

A full-stack financial decision-support platform helping gig workers navigate irregular daily earnings with short-term forecasting, volatility classification, financial-health scoring, and a conservative investment-readiness gate.

| Parameter | Specification |
|:---|:---|
| **Stack** | React 19 (Vite), Node.js, Express 5, Python (FastAPI), MongoDB, Groq API (optional) |
| **Analytics** | 15-day trend + weekday-seasonality income forecasting (MAE/RMSE evaluated) and CV volatility classification lifting macro-F1 from 0.32 to 0.60 |
| **Decision engine** | Safety-first, fail-closed engine synthesizing 5 weighted health factors into investment eligibility — verified across 1,914 cases, cutting simulated forced liquidation from 3.4% to 1.1%, with validated LLM explanations and deterministic fallback |
| **Repository** | [Ha3ar6ous/adaptivefinance-LYProject](https://github.com/Ha3ar6ous/adaptivefinance-LYProject) |

</details>

<details>
<summary><b>02 · clairo — Agentic Healthcare Insurance Coordination</b></summary>
<br/>

An agentic AI-powered healthcare insurance coordination system (DuCO-Agent) that processes multimodal medical documents and scanned bills for dual-plan households, reconciles payer responsibilities, estimates out-of-pocket costs, and generates insurer-specific preauthorization drafts and spoken patient briefings.

| Parameter | Specification |
|:---|:---|
| **Stack** | Next.js, React, TypeScript, Python (FastAPI), PyMuPDF, Tesseract OCR, ReportLab |
| **Orchestration & OCR** | Bounded multi-step orchestrator with evidence-backed OCR extraction, human-in-the-loop review checkpoints, and opt-in LLM reasoning isolated from financial math |
| **Finance & outputs** | Integer-paise Coordination of Benefits (COB) engine with idempotent claim ledger, proportional SVG Sankey cost flows, compliant preauthorization drafts, and offline spoken briefings (91 cross-OS automated checks) |
| **Live Demo** | [clairo-seven.vercel.app](https://clairo-seven.vercel.app/) |
| **Repository** | [Devleo05/clairo](https://github.com/Devleo05/clairo) |

</details>

<details>
<summary><b>03 · Telemedicine (Nabha Model) — Multilingual Rural Health & Clinical Decision Support</b></summary>
<br/>

A rural telemedicine platform integrating four role-based workflows with native-language ML disease prediction across English, Hindi, and Punjabi and an interactive Shannon-entropy symptom elicitation engine.

| Parameter | Specification |
|:---|:---|
| **Stack** | React, Next.js, JavaScript, Python (FastAPI), XGBoost, scikit-learn, MongoDB, Docker |
| **ML pipelines** | Native models for English (220 diseases), Hindi (29), and Punjabi (27) with automated script/language routing (`langdetect`) — 80.0% Top-1 and 93.3% Top-3 accuracy across 15 clinical cases (accepted at ICTEAH 2026) |
| **Platform & backend** | Accessible React workflows across 3 languages, JWT role authorization, MongoDB persistence, and JSON fallback architecture delivering ~180ms p95 latency |
| **Live Demo** | [sihmain-frontend.onrender.com](https://sihmain-frontend.onrender.com/) |
| **Repository** | [killerx1411/NABHAMODEL](https://github.com/killerx1411/NABHAMODEL) |

</details>

<details>
<summary><b>04 · coldstart.ai — Multi-Agent Career Intelligence Platform</b></summary>
<br/>

A MERN-stack multi-agent platform built during KJSCE Codecell HackX '26 that builds a candidate's Career DNA, analyzes GitHub repositories for technical competency, scores startup/job fit, and drafts tailored outreach.

| Parameter | Specification |
|:---|:---|
| **Stack** | React (Vite), Node.js, Express, MongoDB (Mongoose), GitHub API, NVIDIA API (Google Gemma 3 27B IT) |
| **Multi-agent layer** | Specialized backend agent services (`Career DNA`, `GitHub Analysis`, `Opportunity Scoring`, `Outreach & Pitch`) with schema-enforced JSON outputs and exponential-backoff retries |
| **Workflow** | Merges onboarding context with GitHub architectural signals to evaluate startup alignment and generate personalized pitches, inbound messages, and LinkedIn posts |
| **Repository** | [ritzardous/hackx-main](https://github.com/ritzardous/hackx-main) |

</details>

<details>
<summary><b>05 · DwellOps — Residential Maintenance Request Tracker</b></summary>
<br/>

A MERN maintenance request tracker for residential buildings where tenants submit and track repair tickets with live duplicate alerts while managers triage, assign, enforce status workflows, and monitor turnaround metrics.

| Parameter | Specification |
|:---|:---|
| **Stack** | React 19 (Vite), Node.js, Express 4, MongoDB (Mongoose), JWT, Jest, Supertest |
| **Core guarantees** | Role-based tenant isolation, atomic non-skipping status transitions (`findOneAndUpdate` race guards), and MongoDB `$text`-indexed duplicate detection across open tickets |
| **Dashboard & testing** | Aggregation pipeline for status counts, oldest unresolved tickets, and avg Open-to-Resolved hours; 8 test suites / 48 tests passing (~92.6% line coverage) |
| **Repository** | [Devleo05/DwellOps](https://github.com/Devleo05/DwellOps) |

</details>

<details>
<summary><b>06 · rskd — Cybersecurity Risk Intelligence & KPI Platform</b></summary>
<br/>

A zero-backend, file-based cybersecurity risk register, 5×5 risk quantification engine, and interactive GRC KPI platform transforming CSV security records into an offline-ready static reporting and learning suite.

| Parameter | Specification |
|:---|:---|
| **Stack** | Python, pandas, Chart.js, Static HTML/CSS, pytest, GitHub Actions, GitHub Pages |
| **Risk & KPI engine** | 60-risk ISO/IEC 27001:2022 register, 5×5 residual heatmap, and 3-month rolling KPIs (SLA compliance, High-severity MTTR, phishing click rate, median patch latency) |
| **Platform & QA** | 4-page static site (Home, Executive KPI Dashboard, Knowledge Center + 5×5 Calculator, Interactive Security Playground) verified by 22 pytest tests in CI |
| **Live Demo** | [devleo05.github.io/rskd](https://devleo05.github.io/rskd/) |
| **Repository** | [Devleo05/rskd](https://github.com/Devleo05/rskd) |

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
    <img alt="GitHub contribution streak" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/streak-light.svg"/>
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-racecar-dark.svg"/>
    <img alt="GitHub contribution activity" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-racecar.svg"/>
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
    - "Iterating on Finspire's forecasting benchmarks and conservative readiness engine"
    - "Refining clairo's agentic OCR, COB reconciliation, and patient briefing workflows"
    - "Full-stack products with React, Next.js, Node/Express, and FastAPI"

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
