<h1 align="center">Dev Baliga</h1>

<p align="center">
  Full Stack Developer · Building AI-driven products<br/>
  B.Tech, Information Technology · Mumbai, India
</p>

<p align="center">
  <a href="https://linkedin.com/in/dev-baliga"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-B45309?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
  <a href="mailto:devbaliga75@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-92400E?style=for-the-badge&logo=gmail&logoColor=white"/></a>
  <a href="https://github.com/Devleo05"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-78350F?style=for-the-badge&logo=github&logoColor=white"/></a>
</p>

<p align="center">
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=Devleo05&color=B45309&style=flat-square&label=Profile+views"/>
  <a href="https://github.com/Devleo05?tab=repositories"><img alt="Total stars across public repositories" src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2FDevleo05%2FDevleo05%2Foutput%2Fstars.json&style=flat-square&logo=github"/></a>
  <a href="https://github.com/Devleo05?tab=followers"><img alt="GitHub followers" src="https://img.shields.io/github/followers/Devleo05?color=B45309&style=flat-square&logo=github&label=Followers"/></a>
</p>

---

## About

I'm an IT undergrad who ended up spending most of my free time building full-stack products instead of just studying for them. My stack of choice is React/Next.js on the front, Node/Express and FastAPI on the back, with MongoDB or Postgres depending on the project.

Lately I've been drawn to problems where the interesting part is the logic, not just the UI — forecasting income volatility for gig workers, matching candidates to startups using their actual GitHub activity, or getting a symptom-checker to work across three languages. I like projects that force me to think about the backend architecture as much as the frontend polish.

Two internships (Scholar Rank AI, VRNEX) taught me what "production-ready" actually means beyond a working demo — code reviews, real bug counts, and stuff that has to survive contact with real users.

**Currently open to:**
- Full Stack Engineering roles (SDE-1 / Internship)
- AI-adjacent product engineering work
- Hackathons and solid open-source collabs

---

## Tech Stack

<div align="center">

**Languages**

[![Languages](https://skillicons.dev/icons?i=js,py,html,css&theme=dark)](https://skillicons.dev)

**Frontend**

[![Frontend](https://skillicons.dev/icons?i=react,nextjs&theme=dark)](https://skillicons.dev)

**Backend & Databases**

[![Backend](https://skillicons.dev/icons?i=nodejs,express,fastapi,mongodb,postgresql&theme=dark)](https://skillicons.dev)

**Tools & Testing**

[![DevOps](https://skillicons.dev/icons?i=git,github,docker,azure,jenkins&theme=dark)](https://skillicons.dev)

</div>

---

## Applied AI/ML

Not claiming deep ML research chops here — this is the applied, "make the product smarter" kind of AI work:

- **Multilingual symptom triage (Telemedicine):** entropy-driven questioning across Hindi, Punjabi, and English, hitting 93.3% Top-3 accuracy across 15 clinical test cases.
- **Candidate–startup matching (coldstart.ai):** GitHub-derived competency scoring run through NVIDIA Gemma, normalized 0–10 against skill overlap, stack fit, industry, and location.
- **Forecasting (FinPilot):** 15-day income forecasting using trend + weekday seasonality + Coefficient of Variation, evaluated with MAE/RMSE — more statistical modeling than deep learning, but it's the backbone of the product's "intelligence."

---

## Featured Projects

<details>
<summary><b>FinPilot — Financial Intelligence for Gig Workers</b></summary>
<br/>

A full-stack platform helping gig workers make sense of irregular income and make safer investment calls, built across React, Express, FastAPI, and MongoDB, trained on 180 days of transaction data.

| Attribute | Details |
|:---|:---|
| **Stack** | React, Node.js, Python (FastAPI), MongoDB |
| **Core feature** | Adaptive 15-day income forecasting + volatility intelligence (MAE/RMSE evaluated) |
| **Decision engine** | 3 backend services synthesizing 5 weighted health factors — income risk, liquidity, debt — into investment eligibility, with dual fallbacks |
| **Repository** | [View on GitHub](https://github.com/Devleo05) |

The forecasting piece was the fun part — combining trend, weekday seasonality, and CV analysis to actually predict something useful for someone whose income doesn't look like a regular paycheck.

</details>

<details>
<summary><b>coldstart.ai — Career Intelligence Platform</b></summary>
<br/>

An AI-powered platform that connects a candidate's "Career DNA" with startups via multi-agent automation — built for a hackathon, designed to actually work end-to-end.

| Attribute | Details |
|:---|:---|
| **Stack** | React, Node.js, MongoDB, GitHub API |
| **Data model** | 7-collection MongoDB schema merging candidate DNA with GitHub-derived competency insights |
| **Matching engine** | Express-orchestrated agent services + NVIDIA Gemma, scoring opportunities 0–10 across skill overlap, stack, industry, location, and experience |
| **Repository** | [View on GitHub](https://github.com/Devleo05) |

</details>

<details>
<summary><b>Telemedicine — Multilingual Rural Health Platform</b></summary>
<br/>

A telemedicine platform built for accessibility across language barriers, with four role-based workflows and native-language ML triaging baked into the patient flow.

| Attribute | Details |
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

![React](https://img.shields.io/badge/React-D97706?style=flat-square&logo=react&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-B45309?style=flat-square&logo=javascript&logoColor=white)
![REST%20APIs](https://img.shields.io/badge/REST%20APIs-92400E?style=flat-square&logoColor=white)

</td>
</tr>

<tr>
<td width="120" align="center"><b>MAY 2024<br/>—<br/>SEPT 2024</b></td>
<td> 

**Software Development Intern** · VRNEX

Worked on Saarthi, a multilingual platform combining chatbot and audiobook delivery for accessibility-focused users.

- Engineered 8+ core features for Saarthi using JavaScript and API-driven architecture
- Resolved 16+ production bugs across the SDLC, helping ship it to production — earned a Letter of Appreciation for the work

![JavaScript](https://img.shields.io/badge/JavaScript-D97706?style=flat-square&logo=javascript&logoColor=white)
![APIs](https://img.shields.io/badge/APIs-B45309?style=flat-square&logoColor=white)
![Software%20Development](https://img.shields.io/badge/Software%20Development-92400E?style=flat-square&logoColor=white)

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

---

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
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-snake-dark.svg"/>
    <img alt="Snake animation eating the contribution graph" src="https://raw.githubusercontent.com/Devleo05/Devleo05/output/github-snake.svg"/>
  </picture>
</p>

---

## Coding Profiles

[LeetCode](https://leetcode.com) · [Codolio](https://codolio.com/profile/D3v1e0)

---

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

---

## Connect

[devbaliga75@gmail.com](mailto:devbaliga75@gmail.com) · [linkedin.com/in/dev-baliga](https://linkedin.com/in/dev-baliga) · [github.com/Devleo05](https://github.com/Devleo05)

<br/>

<p align="center">
  <sub><i>"The best engineers are not those who write the most code, but those who solve the hardest problems with the least."</i></sub>
</p>
