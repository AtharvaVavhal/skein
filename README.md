<p align="center">
  <img src="brand/03-GitHub/github-readme-banner.png" alt="SKEIN" width="100%">
</p>

<h1 align="center">SKEIN</h1>

<p align="center">
  <strong>Adaptive Financial Crime Intelligence</strong>
  <br>
  Follow the thread.
  <br>
  A Team FORGE Product
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-In_Development-14B8A6?style=for-the-badge">
  <img src="https://img.shields.io/badge/Team-FORGE-0F172A?style=for-the-badge">
  <img src="https://img.shields.io/badge/WCE-Hackathon_2027-64748B?style=for-the-badge">
</p>

---

## Overview

SKEIN is a proposed adaptive financial crime intelligence
platform designed to detect suspicious transactions,
connect related entities, investigate financial activity,
and monitor evolving fraud patterns.

Unlike isolated fraud detection systems, SKEIN aims to
integrate detection, investigation, drift monitoring,
and human feedback into a unified analytical workflow.

## Core Capabilities

| Capability | Description |
| --- | --- |
| DETECT | Identify suspicious financial transactions |
| CONNECT | Discover relationships between financial entities |
| INVESTIGATE | Explore alerts, evidence and transaction timelines |
| ADAPT | Monitor distribution shifts and capture analyst feedback |

## Technology Stack

### Frontend

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)

### Backend

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

### Machine Learning and Analytics

![Scikit Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-14B8A6?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

## Proposed System Architecture

```mermaid
flowchart TD
    A[Transaction Dataset] --> B[Data Preparation]
    B --> C[Feature Engineering]
    C --> D[Fraud Detection Models]
    D --> E[(SQLite Database)]
    E --> F[FastAPI Backend]
    F --> G[React Dashboard]
    G --> H[Alert Investigation]
    G --> I[Entity Graph]
    G --> J[Drift Monitoring]
    H --> K[Analyst Feedback]
    K --> F
```

## Repository Structure

```text
skein/
├── .github/       # GitHub workflows and templates
├── backend/       # FastAPI backend
├── frontend/      # React application
├── ml/            # Machine learning pipeline
├── data/          # Local datasets
├── models/        # Local model artifacts
├── scripts/       # Utility scripts
├── tests/         # Automated testing
├── docs/          # Technical documentation
├── brand/         # Official SKEIN brand assets
├── .gitignore
└── README.md
```

## Development Roadmap

- [x] Project identity and branding
- [x] Repository initialization
- [x] Monorepo architecture
- [ ] Dataset validation
- [ ] Fraud detection baseline
- [ ] Backend API
- [ ] Investigation dashboard
- [ ] Entity relationship visualization
- [ ] Drift monitoring
- [ ] Analyst feedback workflow
- [ ] Integrated prototype
- [ ] Testing and evaluation
- [ ] Final demonstration

## Development Workflow

- `main` is the primary development branch.
- Short-lived `feature/*`, `fix/*` and `docs/*` branches are optional.
- Work on one issue at a time and preserve existing user changes.
- Commits and pushes require explicit human approval of the reviewed changes.
- Use pull requests when the authorized task calls for them.

See [AGENTS.md](AGENTS.md) for repository instructions and the
[development environment guide](docs/technical/development-environment.md) for setup.
The foundation checkpoint is `v0.1.0-foundation`.
Generated build directories remain ignored unless explicitly approved for demo
packaging; dependency directories, datasets, databases and model artifacts must
not be committed.

## Responsible Development

SKEIN is intended for academic research and demonstration.
Only appropriately licensed public or synthetic financial
datasets should be used.

Competition feature implementation requires written organizer confirmation of
team eligibility and permitted pre-event development. Human approval does not
replace this organizer gate.

Model predictions are investigative signals, not definitive
determinations of criminal activity.

## Team FORGE

Developed by Team FORGE for the proposed WCE Hackathon 2027
project.

## Project Status

Repository infrastructure and branding are initialized.
Product implementation, dataset validation and evaluation are pending.
See the [dated project status](docs/technical/project-status.md) for checkpoint
details, verification evidence and unresolved blockers.

---

<p align="center">
  <img src="brand/01-Logos/skein-by-forge-lockup-light.png" width="280" alt="SKEIN by FORGE">
  <br>
  <strong>DETECT · CONNECT · INVESTIGATE · ADAPT</strong>
  <br>
  Follow the thread.
</p>
