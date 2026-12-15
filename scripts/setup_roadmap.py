import subprocess
import json

OWNER = "AtharvaVavhal"
REPO = f"{OWNER}/skein"
PROJECT = "2"

def gh(*args):
    return subprocess.check_output(
        ["gh", *args], text=True
    ).strip()

def gh_json(*args):
    return json.loads(gh(*args))

tasks = [
    # READY — Eligibility and permissions
    ("P0", "hackathon", "Ready",
     "Confirm hackathon eligibility",
     "Obtain written confirmation that second-year students are eligible."),

    ("P0", "hackathon", "Ready",
     "Confirm pre-event development rules",
     "Obtain organizer confirmation of permitted preparation and coding."),

    # BACKLOG — Core engineering
    ("P0", "infrastructure", "Backlog",
     "Configure development environment",
     "Python virtual environment, pinned dependencies and frontend tooling work locally."),

    ("P0", "machine-learning", "Backlog",
     "Validate Sparkov dataset and license",
     "Record provenance, license, schema, class imbalance and temporal coverage."),

    ("P0", "database", "Backlog",
     "Design SQLite database schema",
     "Define transactions, entities, scores and persistent analyst feedback tables."),

    ("P0", "machine-learning", "Backlog",
     "Build data preparation pipeline",
     "Reproducible preprocessing with chronological splits and no future-data leakage."),

    ("P0", "machine-learning", "Backlog",
     "Train logistic regression baseline",
     "Report precision, recall, F1, PR-AUC and confusion matrix on held-out data."),

    ("P0", "backend", "Backlog",
     "Develop FastAPI endpoints",
     "Validated endpoints expose alerts, transactions, related entities and feedback."),

    ("P0", "frontend", "Backlog",
     "Build React dashboard",
     "Dashboard displays risk metrics, alert queue and navigation using SKEIN branding."),

    ("P0", "frontend", "Backlog",
     "Implement transaction investigation",
     "Display flagged transaction details, related entities and chronological activity."),

    ("P0", "analytics", "Backlog",
     "Implement drift monitoring",
     "Compare two time windows, report measurable changes and explain limitations."),

    ("P0", "backend", "Backlog",
     "Implement analyst feedback",
     "Persist review decisions and support later evaluation without treating reviews as confirmed labels."),

    ("P0", "testing", "Backlog",
     "Integrate and test prototype",
     "End-to-end local demo passes tests and includes a technical note and reproducible setup."),

    # BACKLOG — Competitive enhancements
    ("P1", "machine-learning", "Backlog",
     "Train XGBoost challenger",
     "Train and evaluate XGBoost using the same chronological evaluation protocol."),

    ("P1", "frontend", "Backlog",
     "Build interactive entity graph",
     "Cytoscape.js visualizes related customers, cards, merchants and transactions."),

    ("P1", "machine-learning", "Backlog",
     "Implement model explainability",
     "Display understandable risk factors for flagged transactions."),

    ("P1", "analytics", "Backlog",
     "Compare model performance",
     "Compare champion and challenger using validation, test metrics and estimated costs."),

    ("P2", "analytics", "Backlog",
     "Advanced adaptive intelligence",
     "Evaluate delayed labels, model promotion and optional enhancements after P0 completion."),

    # DONE — Project foundation
    ("P0", "documentation", "Done",
     "Finalize project identity and branding",
     "SKEIN name, tagline, logo and visual identity established."),

    ("P0", "documentation", "Done",
     "Finalize technology stack",
     "Project technology stack documented and selected."),

    ("P0", "infrastructure", "Done",
     "Initialize GitHub repository",
     "Private repository created and cloned."),

    ("P0", "infrastructure", "Done",
     "Create monorepo architecture",
     "Frontend, backend, ML, data, tests and documentation directories initialized."),

    ("P0", "documentation", "Done",
     "Integrate brand assets",
     "Official SKEIN brand assets committed."),

    ("P0", "documentation", "Done",
     "Create professional README",
     "Project overview, stack and architecture documented."),

    ("P0", "infrastructure", "Done",
     "Merge development branch into main",
     "Main branch synchronized and selected for solo development."),

    ("P0", "documentation", "Done",
     "Create and commit project handbook",
     "Project foundation handbook committed to the repository."),

    ("P0", "infrastructure", "Done",
     "Configure GitHub social preview",
     "Social preview uploaded to repository settings."),

    ("P0", "infrastructure", "Done",
     "Create GitHub project board",
     "Private SKEIN Development Roadmap created.")
]

project = gh_json(
    "project", "view", PROJECT,
    "--owner", OWNER, "--format", "json"
)

project_id = project["id"]

fields = gh_json(
    "project", "field-list", PROJECT,
    "--owner", OWNER, "--format", "json",
    "--limit", "100"
)["fields"]

status_field = next(f for f in fields if f["name"] == "Status")
priority_field = next(f for f in fields if f["name"] == "Priority")

statuses = {
    o["name"]: o["id"]
    for o in status_field["options"]
}

priorities = {
    o["name"]: o["id"]
    for o in priority_field["options"]
}

# Validate required options before creating anything.
for name in ("Ready", "Backlog", "Done"):
    if name not in statuses:
        raise SystemExit(f"Missing status option: {name}")

for name in ("P0", "P1", "P2"):
    if name not in priorities:
        raise SystemExit(f"Missing priority option: {name}")

existing = gh_json(
    "issue", "list", "--repo", REPO,
    "--state", "all", "--limit", "1000",
    "--json", "title,url,state"
)

issues = {i["title"]: i for i in existing}

def project_items():
    return gh_json(
        "project", "item-list", PROJECT,
        "--owner", OWNER,
        "--format", "json", "--limit", "1000"
    )["items"]

items = {
    i.get("content", {}).get("url"): i["id"]
    for i in project_items()
}

for priority, module, status, title, criteria in tasks:

    print(f"\n[{priority}] {title}", flush=True)

    if title in issues:
        url = issues[title]["url"]
        print("  Existing issue reused.")
    else:
        body = (
            f"## Objective\n{title}\n\n"
            f"## Acceptance criteria\n- [ ] {criteria}\n\n"
            f"## Priority\n{priority}\n\n"
            f"## Module\n{module}\n\n"
        )

        if status == "Backlog":
            body += (
                "## Dependency\n"
                "Competition eligibility and pre-event "
                "development permissions must be confirmed.\n"
            )

        if status == "Done":
            body = body.replace("- [ ]", "- [x]")

        url = gh(
            "issue", "create", "--repo", REPO,
            "--title", title, "--body", body,
            "--label", priority, "--label", module,
            "--assignee", OWNER
        )

    if url not in items:
        result = gh_json(
            "project", "item-add", PROJECT,
            "--owner", OWNER, "--url", url,
            "--format", "json"
        )
        items[url] = result["id"]

    item_id = items[url]

    gh(
        "project", "item-edit",
        "--id", item_id,
        "--project-id", project_id,
        "--field-id", priority_field["id"],
        "--single-select-option-id", priorities[priority]
    )

    gh(
        "project", "item-edit",
        "--id", item_id,
        "--project-id", project_id,
        "--field-id", status_field["id"],
        "--single-select-option-id", statuses[status]
    )

    if status == "Done":
        state = gh_json(
            "issue", "view", url, "--json", "state"
        )["state"]

        if state != "CLOSED":
            gh("issue", "close", url)

    print(f"  Configured: {url}", flush=True)

print("\nSKEIN ROADMAP SETUP COMPLETE")
print(f"Processed {len(tasks)} tasks.")
