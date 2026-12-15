# SKEIN — Development Environment

Team FORGE | WCE Hackathon 2027
Related issue: #4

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
Brand tokens are maintained in brand/05-Design-Tokens/.

##erification

- Python dependency checks passed.
- Logistic regression smoke test passed.
- XGBoost smoke test passed.
- SQLite smoke test passed.
- FastAPI smoke test passed.
- Frontend lint and production build passed.
- Light and dark theme rendering verified.
- Theme switching verified.
- Browser console verification pending.

## Development Workflow

- main is the primary development branch.
- Feature branches are optional.
- Python dependencies are locked in requirements.txt.
- Frontend dependencies are locked in package-lock.json.
- Secrets, datasets and local databases must not be committed.

## Current Limitations

The frontend is an environment smoke-test application,
not the actual financial intelligence dashboard.

Competition eligibility and pre-event development
permissions require organizer confirmation.
