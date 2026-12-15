# SKEIN agent guide

## Project context and permission gate

SKEIN (Adaptive Financial Crime Intelligence) is a proposed local-first academic
platform by Team FORGE for WCE Hackathon 2027, PS1. The tagline is **Follow the
thread.** Its four pillars are DETECT, CONNECT, INVESTIGATE and ADAPT. Risk scores
support analyst investigation; they are not proof of fraud or criminal activity.

**Do not implement competition features until both eligibility and pre-event
development permission are confirmed in writing by the organizers.** Track
eligibility in
[#2](https://github.com/AtharvaVavhal/skein/issues/2) and permitted preparation and
coding in [#3](https://github.com/AtharvaVavhal/skein/issues/3). Record the written
confirmation and its scope before starting implementation. A closed environment issue or an existing scaffold does
not satisfy this gate. The handbook is team planning, not official event rules.

Work within the explicitly authorized task scope. Commits and pushes require human
approval of the concrete changes. Do not infer approval for remote mutations,
dependency installation, dataset acquisition or feature implementation from a
documentation task. Organizer permission and human approval are separate gates.

## Read first and resolve discrepancies

- `README.md`: overview, proposed architecture and current branching strategy.
- `docs/SKEIN_Project_Handbook_v1.0.pdf`: product flow, packaging, evaluation,
  priorities, team roles and competition constraints.
- `docs/technical/development-environment.md`: local setup and workflow.
- `docs/technical/project-status.md`: dated observations, checkpoint, validation
  evidence, unresolved discrepancies and blockers. Refresh observations before use.
- `requirements.txt`, `frontend/package.json`, `frontend/package-lock.json`,
  `frontend/components.json`: actual dependency and UI configuration.
- `brand/README.md`, `brand/04-Brand-Guidelines/SKEIN-Brand-Guidelines.pdf` and
  `brand/05-Design-Tokens/`: official identity and tokens.
- The selected GitHub issue, acceptance criteria and milestone, using read-only
  `gh` commands unless a later task explicitly authorizes changes.

Preserve explicit user instructions and existing code/configuration. Distinguish
planned behavior from implemented behavior. Report conflicts instead of silently
rewriting source documents or assuming that historical checks passed today.

## Architecture to preserve

| Layer | Selected tools and responsibility |
| --- | --- |
| Frontend | React with JavaScript/JSX, Vite, npm, Tailwind CSS v4, shadcn/ui Radix Nova, Lucide React, React Router, Recharts and Cytoscape.js. Use browser Fetch API for HTTP. |
| Backend | Python 3.11, FastAPI, Uvicorn and Pydantic; Python `sqlite3` with SQL for persistence. |
| Offline intelligence | Pandas, NumPy, SciPy and scikit-learn logistic regression baseline; XGBoost as the optional challenger. |
| Storage and demo | SQLite holds transactions, entity links, precomputed scores, analytics inputs and persistent analyst reviews. FastAPI will serve the built React `frontend/dist/`. |

Planned flow: licensed timestamped data -> preparation -> past-only features ->
offline training/evaluation -> precomputed SQLite scores -> FastAPI -> React.
Reviews flow React -> FastAPI -> SQLite, with verified outcomes kept separately.
Training remains outside request handling. The initial demo must not load model
pickle files or require live retraining, cloud connectivity or an external service.

Do not migrate to TypeScript, a separate Node backend, another database, Neo4j,
Kafka, MongoDB or an agent framework. Do not add dependencies or upgrade lockfiles
as incidental cleanup. Keep optional exploration tools separate from required
demo dependencies; check `requirements.txt` before assuming a tool is available.

Protect P0: integrated alerts and evaluation where labels exist, related entities
and timelines, two-window monitoring, persistent reviews, reproducible setup and
technical notes. Add P1/P2 work only after P0 works and the task authorizes it.
Installed graph/model libraries do not imply those features are implemented.

## Repository map

| Path | Responsibility |
| --- | --- |
| `frontend/` | React application, Vite configuration and frontend tooling. |
| `frontend/src/components/ui/` | Reusable shadcn primitives. |
| `frontend/src/lib/` | Shared frontend helpers. |
| `backend/app/api/`, `schemas/`, `services/`, `core/`, `db/` | API routes, validation, business logic, configuration and persistence. |
| `ml/features/`, `evaluation/`, `notebooks/` | Reusable features, evaluation and exploration. |
| `data/raw/`, `processed/`, `synthetic/` | Ignored local datasets; retain tracked `.gitkeep` files. |
| `models/` | Ignored local offline artifacts. |
| `tests/backend/`, `tests/ml/` | Backend and ML tests. |
| `docs/` | Handbook, technical guidance, architecture and decisions. |
| `brand/` | Official logos, icons, guidelines, tokens and references. |
| `scripts/setup_roadmap.py` | GitHub mutation script: creates issues, edits project fields and closes issues. Never execute as a read-only verification step; require explicit authorization. |
| `.github/` | GitHub workflows and templates. |

## Coding conventions

- Follow nearby formatting and the existing ESLint configuration. Use ES modules,
  functional React components and hooks; `.jsx` for JSX, `.js` for utilities,
  PascalCase component names and camelCase JavaScript identifiers. Avoid unrelated
  formatting changes, especially in generated UI files.
- Keep UI primitives in `src/components/ui`, shared helpers in `src/lib`, and use
  the existing `@/` alias. `components.json` specifies `radix-nova`, `tsx: false`,
  `rsc: false`, CSS variables and Lucide icons. Preserve those choices.
- Tailwind v4 is integrated through `@tailwindcss/vite` and CSS `@theme` in
  `src/index.css`. `brand/05-Design-Tokens/tailwind-theme.js` is a reference snippet,
  not the active Vite configuration; do not introduce a v3 configuration workflow.
- Prefer semantic HTML, accessible labels and keyboard interaction. Provide clear
  loading, empty and error states when authorized features are implemented.
- Use Python snake_case functions/modules, PascalCase classes, four-space
  indentation and type hints on API/service boundaries. Check configured tooling
  before claiming formatter or linter coverage; do not add tooling incidentally.
- Keep request handling, Pydantic schemas, services, persistence and offline ML
  responsibilities separate. Avoid importing training or notebooks into the API.
  Return validated, stable API shapes and use parameterized SQL.
- Keep feature definitions reusable between preparation and scoring. Document
  assumptions and non-obvious decisions under `docs/technical/` or
  `docs/decisions/` when that documentation is in scope.

## Data, leakage prevention and chronological evaluation

These are requirements for future authorized implementation, not completed work.

1. Sparkov (`kartik2112/fraud-detection`) is a candidate; PaySim is a backup.
   Validate source, license, schema, timestamp semantics, temporal coverage,
   identifiers, fraud counts and imbalance before selection or use. Record
   provenance, acquisition date, dataset version/hash and any sampling or synthetic
   supplements. Never invent counts, license conclusions or performance metrics.
2. Sort by event time and establish explicit chronological train, validation and
   test boundaries before fitting preprocessing or models. Handle equal timestamps,
   duplicates and overlapping source files explicitly so the same observation
   cannot appear across splits. Do not use shuffled random splits as the headline
   evaluation. Document any departure forced by the data.
3. Each feature may use only information available at scoring time. Rolling counts,
   spend aggregates and entity graph context must exclude future events; define
   whether the current event is included. Past context can carry across temporal
   boundaries only as it would in deployment, without future outcomes. Add an
   appropriate gap if feature/label windows overlap split boundaries.
4. Exclude fraud labels, analyst decisions, post-investigation outcomes and
   post-event information from predictors. Treat raw IDs as join keys by default,
   not numeric predictive signals. Audit target proxies and duplicate records.
   Repeated entities over time require documented deployment assumptions; do not
   accidentally claim evaluation on unseen entities.
5. Fit imputers, encoders, scalers, feature selection and resampling on training
   data only, preferably with scikit-learn pipelines. Apply fitted transforms to
   later windows. Never rebalance validation/test sets or normalize on all data.
6. Train logistic regression first. Select hyperparameters, calibration if used,
   alert thresholds and explicit false-positive/false-negative cost assumptions
   using training/validation only. Keep the final test window untouched until the
   protocol and model are fixed; do not repeatedly tune against its results.
7. Compare XGBoost on the same split boundaries, available information and reporting
   protocol. Record feature list, preprocessing, seed, dependency versions, model
   configuration, window sizes and class counts so results can be reproduced.
8. Report precision, recall, F1, PR-AUC (name the calculation, e.g. average
   precision) and confusion matrix where verified labels permit, along with the
   threshold and support. Accuracy alone is inadequate for rare fraud. State
   undefined metrics or missing labels instead of fabricating values.
9. Compare at least two defined time windows for drift. Distribution shifts or
   changed alert rates do not prove concept drift or fraud. Document seasonality,
   sample sizes, missingness and limits of PSI/KS/CUSUM if used. Do not add automatic
   retraining or model promotion to the initial prototype.
10. Persist analyst decisions separately from verified fraud labels, with their
    provenance and timestamps. Delayed outcomes become available only at their
    availability time. Never feed a review back into evaluation as ground truth
    without independent verification and an explicitly authorized protocol.

## Validation commands and honest reporting

Use existing environments. Documented runtimes are Python 3.11.9, Node 24.22.1,
npm 11.6.2 and Git 2.54.0. `requirements.txt` pins Python packages; npm lockfile v3
locks resolved frontend packages even though the manifest uses version ranges.
Run setup or download commands only when the task authorizes them; reuse existing
environments and preserve lockfiles.

| Check | Command and working directory | Limits |
| --- | --- | --- |
| Python dependencies | Root: `.venv/bin/python -m pip check` | Dependency compatibility only; not backend/ML correctness. |
| Frontend lint | `frontend/`: `npm run lint` | Existing ESLint checks. |
| Frontend production build | `frontend/`: `npm run build` | Writes ignored `dist/`; use `-- --outDir <temporary-directory>` to preserve an existing local build. |
| Backend tests, once added | Root: `.venv/bin/python -m pytest tests/backend` | Confirm tests exist before running; no collection is not a pass. |
| ML tests, once added | Root: `.venv/bin/python -m pytest tests/ml` | Confirm tests exist before running; no collection is not a pass. |
| Development server, when requested | `frontend/`: `npm run dev` | Interactive smoke check; not an automated test. |
| Change review | Root: `git diff --check`, `git diff`, `git status --short` | Include untracked files explicitly in review. |

Check available scripts, test suites and backend entry points before running
commands. Do not present pytest's no-tests-collected exit as a pass, invent an
Uvicorn module path, or treat historical smoke checks as current results. For code
changes, test relevant behavior: API validation and persistence; deterministic
past-only features and split isolation; UI state/navigation and accessible use.
Use small synthetic fixtures. Documentation-only changes require content, scope
and whitespace review rather than tests that mirror the documentation. Report
exact checks run, outcomes, warnings and anything not verified.

## Security and resource rules

- Never expose tokens, passwords, `.env` values or personal financial data in
  output, logs, screenshots, issues or commits. Do not read credential stores
  without explicit task authorization. Keep examples sanitized; use anonymized
  or synthetic identifiers.
- Never commit raw datasets, derived bulk data, databases, database journals,
  model artifacts or dependency directories. Generated build directories remain
  ignored unless explicitly approved for demo packaging. Use `data/` and `models/`
  for local artifacts, not source folders. Review tracked files as well as ignore
  rules; `.gitignore` is not a guarantee of privacy or a complete artifact policy.
- Root ignores cover data subdirectories, `models/*`, `.env*` (except
  `.env.example`), Python caches/venvs, node_modules, databases including WAL/SHM,
  `*.pkl` and `*.joblib`. Frontend ignores include `dist/`. Other model formats or
  data stored elsewhere may not be covered; verify paths before any later commit.
- Do not deserialize untrusted pickle/joblib artifacts. Validate API input, bound
  result sizes and avoid exposing raw records through errors. Keep local services
  local by default; public deployment is a separate authorized task.
- Check available disk space before large work. Reuse existing environments,
  prefer small samples and temporary outputs, and avoid duplicate datasets, caches,
  full renders and artifacts. Remove only
  temporary files created by the current task, never user files/environments.

## Brand guidelines

- Use official assets from `brand/`, with appropriate light/dark variants. Keep
  SKEIN, Team FORGE, the descriptor, tagline and four pillar names consistent.
- Palette: Midnight Navy `#0F172A`, Electric Teal `#14B8A6`, Deep Slate `#1E293B`,
  Steel Grey `#64748B`, Ice White `#F8FAFC`, Pure White `#FFFFFF`.
- Space Grotesk for display/headings, Inter for interface/body, JetBrains Mono for
  transaction IDs and telemetry. Fonts are bundled through local Fontsource
  packages; preserve the existing variable-font aliases in `src/index.css`.
- Use shared semantic tokens and preserve both themes. Ensure readable contrast
  and provide text/icon context rather than color alone for risk/status.
- The brand PDF requires solid flat colors, with no gradients, drop shadows,
  outer glows or 3D effects. Do not distort or recolor official logos. Report
  existing deviations rather than editing unrelated UI outside task scope.

## Git workflow and one-issue discipline

- Start with `git status`, inspect the current diff and preserve all user changes.
  Work on one selected issue at a time; check its scope, dependencies, priority and
  acceptance criteria. Do not run roadmap automation as a read-only check.
- `main` is the primary development branch. Feature branches are optional; use a
  pull request when the authorized task calls for one. Historical `develop`
  guidance does not override this workflow.
- Obtain human approval before every commit or push unless that action is already
  explicitly authorized for the reviewed changes. Do not close issues, change
  project status or perform other GitHub mutations without task authorization.
- For later authorized branches, retain `feature/*`, `fix/*`, `docs/*` naming and
  concise `feat:`, `fix:`, `docs:`, `chore:` style messages. Review the exact diff
  and staged paths; avoid broad staging, destructive resets, force pushes or
  amending another person's work. Remote mutations require task authorization.

## Review and handoff

- Meet the selected task's acceptance criteria within authorized scope, with
  organizer prerequisites satisfied for competition implementation.
- Keep changes minimal, preserve the architecture and user work, and exclude
  secrets, datasets, databases, model artifacts and incidental dependency updates.
  Generated builds remain ignored unless explicitly approved for demo packaging.
- Run relevant available checks and report actual results, missing tests,
  unverified behavior, limitations and blockers.
- Review `git diff --check`, the complete diff and final status. Read untracked
  files explicitly because ordinary `git diff` omits them. Report all changed
  files, validation evidence, unresolved discrepancies and the next recommended task.
- Present concrete, reviewable changes and stop for human approval when requested.
  Never treat a handoff as implicit authorization to commit, push or start another
  issue. Do not send messages to others without explicit instruction.
