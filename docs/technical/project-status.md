# SKEIN Project Status

Snapshot date: 15 December 2026 (Asia/Kolkata).

This document separates dated observations from the durable instructions in
[AGENTS.md](../../AGENTS.md). GitHub figures below come from the earlier read-only
onboarding inspection on this date; they were not refreshed during documentation
refinement. Historical validation is not evidence that later changes pass.

## Foundation checkpoint and Git state

- Foundation checkpoint: `v0.1.0-foundation`, an existing annotated local tag
  describing the project foundation and development environment. Read-only
  inspection during this refinement confirmed it points to `4453f12`.
- At onboarding, `main` was at `4453f12` (`chore: finalize SKEIN development
  environment`), matching the local `origin/main` reference. This was not a fresh
  fetch. `develop` and its remote reference were at `e63cdf7`.
- History records repository initialization, brand integration, PR #1 merging
  `develop` into `main`, the handbook, roadmap automation, pinned Python
  dependencies and the frontend environment scaffold.
- The onboarding working tree began clean. Its sole change was an untracked
  root `AGENTS.md`, retained and refined in this task. The new status document is
  also untracked; ordinary `git diff` omits both files until staged.
- Current approved workflow: `main` is primary, short-lived feature branches are
  optional, and commits and pushes require human approval of reviewed changes.
  This refinement neither commits nor changes GitHub state.

## Observed repository state

| Area | Observation from onboarding |
| --- | --- |
| Frontend | Environment smoke test with theme toggle and shadcn button; no investigation dashboard. |
| UI/helpers | `button.jsx` is the UI primitive; `utils.js` re-exports `cn`. |
| Backend | API, schemas, services, core and database directories contain only placeholders; no runnable backend entry point. |
| ML and artifacts | Feature, evaluation, notebook and model directories contain only placeholders. Jupyter is mentioned in the handbook but is not pinned in `requirements.txt`. |
| Data | Raw, processed and synthetic directories contain only placeholders. Sparkov is a candidate, PaySim a backup; provenance, license and suitability remain unvalidated. No dataset metrics exist. |
| Tests and CI | Backend/ML test directories and GitHub workflows/templates contain only placeholders. No `npm test` script or browser test suite exists. No Python formatter or linter is configured. |
| Documentation | Handbook and environment guide exist; architecture and decision directories contain placeholders. |
| Brand | Official assets, guidelines and tokens are present. |

The planned system retains offline training and precomputed scores in SQLite,
with FastAPI serving APIs and the built React application. Product implementation
and evaluation remain pending.

## Resource snapshot

Onboarding measured approximately **8.2 GiB available** on the filesystem. Selected
local directory sizes were `.git`: 21 MiB, `brand/`: 22 MiB, `.venv/`: 345 MiB and
`frontend/node_modules/`: 309 MiB (rounded tool readings). Existing environments
and `frontend/dist/` were present. These are historical measurements, not storage
reservations; recheck available space before large work.

Generated builds remain ignored unless explicitly approved for demo packaging.
Dependencies, datasets, databases and model artifacts must not be committed.

## GitHub roadmap snapshot

The read-only onboarding inspection found 28 issues: **17 open, 11 closed**.
PR #1 was merged. No GitHub mutations were performed.

| Milestone | State | Open issues | Closed issues |
| --- | --- | --- | --- |
| M1 - Project Foundation | Closed | 0 | 10 |
| M2 - Technical Foundation | Open | 4 | 1 |
| M3 - Core Intelligence | Open | 3 | 0 |
| M4 - Investigation Platform | Open | 4 | 0 |
| M5 - Adaptive Intelligence | Open | 5 | 0 |
| M6 - Competition Readiness | Open | 1 | 0 |

All six milestones had no due date. Issue #26 selected `main` for solo development.

## Verification evidence

The original environment note reported successful logistic regression, XGBoost,
SQLite and FastAPI smoke tests, Python dependency checks, frontend lint/build,
light/dark rendering and theme switching. Those are historical author-reported
checks; onboarding did not rerun the model, API or browser smoke tests.

During onboarding, the agent actually verified:

- Node 24.22.1, npm 11.6.2 and Python 3.11.9 in the existing environment.
- Frontend manifest dependency declarations match the lockfile root entries.
- `npm run lint`: passed.
- `npm run build -- --outDir <temporary-directory>`: passed. Vite warned that the
  output was outside the project root and would not be emptied. The temporary
  directory was removed; existing `frontend/dist/` was preserved.
- `.venv/bin/python -m pip check`: no broken requirements found. pip reported its
  cache directory was not writable and disabled the cache.
- Ignore-rule probes covered local datasets, models, secrets, databases, Python
  artifacts and frontend build/dependency paths; only placeholder data/model files
  were tracked. This was not a comprehensive security audit.
- Tracked-file diff and explicit untracked `AGENTS.md` whitespace review passed.

Browser console verification remains pending. No backend or ML tests were run
because no tests existed; no dataset performance metrics were calculated.

This documentation refinement requires scope, content and whitespace checks only.
Its actual check results are reported in the task handoff; it does not rerun or
extend the earlier application validation claims.

## Discrepancies and blockers

- **Organizer gate:** [#2](https://github.com/AtharvaVavhal/skein/issues/2)
  (written second-year eligibility confirmation) and
  [#3](https://github.com/AtharvaVavhal/skein/issues/3) (permitted preparation and
  pre-event coding) were open. Neither a foundation tag nor human approval of
  documentation clears these prerequisites for competition features.
- The handbook still describes `develop` integration and stable `main`, and its
  readiness section references the earlier foundation commit. README and current
  instructions now use `main` as primary. The PDF remains unchanged.
- `frontend/README.md` retains generic Vite guidance, including a TypeScript
  suggestion. The selected stack remains JavaScript. HTML title/favicon and unused
  assets/styles retain scaffold content; application source was not changed.
- `App.jsx` uses `shadow-sm`, conflicting with the brand PDF's no-shadow rule.
  This source discrepancy remains unresolved.
- Closed issue #4 retains an unchecked acceptance checkbox and an organizer
  dependency in its body. Its closure is not evidence of organizer approval;
  issue state and content were left unchanged.
- Dataset selection/license validation, product implementation, automated product
  tests and browser verification remain outstanding.

The malformed Verification heading and README branching conflict were corrected
in this documentation refinement. Resolve remaining discrepancies only within an
explicitly authorized task.

Recommended next task: obtain written eligibility confirmation for #2, then
resolve #3, one issue at a time. Do not contact organizers without explicit
instruction. After both organizer gates and human approval, consider dataset and
license validation (#5); no dataset acquisition is authorized by this refinement.
