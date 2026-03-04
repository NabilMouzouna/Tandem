# Tandem

> Two minds, one direction. A framework for solo developers who build with AI like a real team.

You are the **Engineering Manager**. AI sessions are your **contractors** (architect, programmer, designer, reviewer, tester). This repo is the single source of truth: tasks, PRs, ADRs, and context. Your **app code** lives in a separate **workspace** directory (you set the path in `ai-context/workspace.md`).

---

## How to get started

**1. One-time setup** (after clone or “Use this template”)

- Set workspace path in **`ai-context/workspace.md`** (default: `../app` — your app repo lives there).
- Fill **`ai-context/stack.md`** and **`ROADMAP.md`**.  
- Python 3 required for scripts (no `pip` needed; optional: `pip install -r scripts/requirements.txt` for nicer terminal).

**2. Option A — Start from a product idea**

```bash
python scripts/request.py
```

- Enter a short title and paste your product/feature idea (end with a line containing only `.`).
- Script creates `docs/requests/REQUEST-001.md` and prints what to do next.
- **In Cursor:** Open `.cursor/rules/architect.mdc` + `docs/requests/REQUEST-001.md`, then say:  
  *"Discuss this request. Ask quality questions, then propose ADRs, system design, tech stack, cost/infra, and suggested tasks."*
- Create tasks from the Architect’s list with the interactive script (step 3).

**3. Option B — Create a task directly**

```bash
python scripts/new_task.py
```

- Interactive: title, description, acceptance criteria (end with `.`), type, priority. Leave **Assigned to** blank → role is inferred (e.g. “make the button work” → programmer) and the task is created in `tasks/programmer/backlog/`.
- **Example CLI:** `python scripts/new_task.py 7 "Implement auth middleware" feature high programmer`

**4. Implement the task**

- Move the task to `tasks/<role>/in-progress/` if needed. Create branch in **workspace**: `git checkout -b feature/TASK-007-auth-middleware`.
- **In Cursor:** Open `.cursor/rules/programmer.mdc` + `tasks/programmer/in-progress/TASK-007.md`. Say: *"Pick up TASK-007 and implement it."*  
- AI reads `ai-context/workspace.md` and edits code only in the workspace.

**5. When code is done** — Programmer creates `prs/awaiting-review/PR-XXX.md`. You set reviewer/tester, move to `prs/in-review/`, run Reviewer and Tester sessions (see table below). You approve or reject; only you merge (in the workspace repo).

**6. Check status anytime**

```bash
python scripts/status.py
```

- Task/PR counts and a short **Next step** (e.g. “Work on TASK-007: load programmer.mdc + …”).

---

## Scripts (examples)

| What | Command |
|------|--------|
| Status + next step | `python scripts/status.py` |
| New product request (discuss with Architect) | `python scripts/request.py` |
| New task (interactive, role inferred) | `python scripts/new_task.py` |
| New task (CLI) | `python scripts/new_task.py 3 "Add login form" feature high designer` |

---

## What to load in Cursor (session cheatsheet)

| Session | Load | Say |
|---------|------|-----|
| **Discuss with Architect** | `architect.mdc` + `docs/requests/REQUEST-XXX.md` | “Discuss this request. Ask quality questions, then propose ADRs, system design, tech stack, cost/infra, and suggested tasks.” |
| **Implement task** | `programmer.mdc` + `tasks/programmer/in-progress/TASK-XXX.md` | “Pick up TASK-XXX and implement it.” |
| **Design UI** | `designer.mdc` + spec or task in `tasks/designer/` | “Design the UI for this spec/task.” |
| **Review PR** | `reviewer.mdc` + `prs/in-review/PR-XXX.md` | “Review this PR.” |
| **Test PR** | `tester.mdc` + `prs/in-review/PR-XXX.md` | “Test this PR.” |

Full table: [docs/SESSION-CHEATSHEET.md](docs/SESSION-CHEATSHEET.md).

---

## Workspace vs Tandem

- **Tandem** (this repo): tasks, PRs, rules, ADRs, specs, `ai-context/`. No app code here.
- **Workspace**: your app repo. Path in **`ai-context/workspace.md`** (e.g. `../app` or `C:/dev/my-app`). All code edits and branches happen there.

---

## Folder structure (concise)

```
.cursor/rules/     Role definitions (.mdc). Load one per session.
.cursor/skills/    Optional .md per role to extend the agent.
ai-context/        stack.md, conventions.md, workspace.md — read by every AI
docs/requests/     REQUEST-XXX.md (product ideas → discuss with Architect)
docs/adr/          ADRs (why we chose X)
docs/specs/        Feature specs
tasks/<role>/      backlog | in-progress | done  (programmer, architect, designer, tester, reviewer)
tasks/unassigned/  Not yet assigned
prs/               awaiting-review | in-review | merged
scripts/           request.py, new_task.py, status.py (Python)
```

---

## Roles

| Role | Rule file | Use for |
|------|-----------|--------|
| **Programmer** | `programmer.mdc` | Implement tasks; code lives in workspace. |
| **Architect** | `architect.mdc` | Discuss requests, ADRs, system design, tech stack, cost/infra, suggest tasks. |
| **Designer** | `designer.mdc` | UI/UX specs and mockups. |
| **Reviewer** | `reviewer.mdc` | Code review (feedback in PR file). |
| **Tester** | `tester.mdc` | QA and tests (report in PR file). |

---

## Rules of engagement

- Nothing starts without a ticket. Nothing merges without your approval.
- Every architectural decision → ADR in `docs/adr/`.
- AI never self-assigns; you assign (move task file to `tasks/<role>/` or set Assigned to).
- Tests ship with the feature.

Details: [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Optional

- **Nicer terminal:** `pip install -r scripts/requirements.txt` (uses `rich` for panels/prompts).
- **Agent skills:** Add `.md` files under `.cursor/skills/<role>/` to extend that role; rule files instruct the AI to load them when present.
- **Key paths:** `ROADMAP.md`, `docs/adr/`, `docs/specs/`, `ai-context/`, `tasks/<role>/`, `prs/`.

---

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Same workflow: tasks in role folders, PRs as markdown, only you merge.
