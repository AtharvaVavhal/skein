# SKEIN — Development Environment

Team FORGE | WCE Hackathon 2027

Related issue: [#4](https://github.com/AtharvaVavhal/skein/issues/4)

Foundation checkpoint: `v0.1.0-foundation`. See the
[project status](project-status.md) for dated evidence and unresolved discrepancies.
Setup commands below require task authorization; prefer existing environments.

## Runtime Requirements

- Python 3.11.9
- Node.js 24.22.1
- npm 11.6.2
- Git 2.54.0
- SQLite
- GitHub CLI

## Backend Setup

From the repository root:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python -m pip check

## Frontend Setup

    cd frontend
    npm ci
    npm run dev

## Frontend Validation

    npm run lint
    npm run build

## Frontend Technology

- React
- Vite
- JavaScript
- Tailwind CSS v4
- shadcn/ui (Radix Nova)
- Lucide React
- React Router
- Recharts
- Cytoscape.js

## Design System

- Midnight Navy: #0F172A
- Electric Teal: #14B8A6
- Deep Slate: #1E293B
- Steel Grey: #64748B
- Ice White: #F8FAFC
- Pure White: #FFFFFF

Typography:

- Space Grotesk
- Inter
- JetBrains Mono

Fonts are bundled locally.
Brand tokens are maintained in `brand/05-Design-Tokens/`.

## Verification

Run the validation commands above and `python -m pip check` in the active Python
virtual environment. Report the actual results and distinguish dependency checks,
builds, model smoke tests and browser checks. Historical verification claims and
remaining browser checks are recorded in [project status](project-status.md).
No backend or ML correctness claim follows from a successful dependency check.

Generated build directories remain ignored unless explicitly approved for demo
packaging. `npm run build` writes `frontend/dist/`; use
`npm run build -- --outDir <temporary-directory>` when preserving an existing local
build, then remove only temporary output created by the current task.

## Development Workflow

- `main` is the primary development branch.
- Short-lived feature, fix and documentation branches are optional.
- Work on one issue at a time. Commits and pushes require explicit human approval.
- GitHub issue and project mutations require task authorization.
- Python dependencies are pinned in `requirements.txt`.
- Frontend dependencies are locked in `frontend/package-lock.json`.
- Secrets, datasets and local databases must not be committed.

## Current Limitations

See [project status](project-status.md) for the observed implementation state,
missing test coverage and unresolved discrepancies.

Competition eligibility and pre-event development
permissions require written organizer confirmation before competition feature
implementation. Human approval does not replace this gate.
