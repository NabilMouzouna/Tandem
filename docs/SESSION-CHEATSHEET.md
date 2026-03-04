# Session cheatsheet — what to load in Cursor

Load **fewer files** and still get the job done. Each row is one session type; load the files listed and you (or the AI) have enough context.

| Session | Load these files | Then say / do |
|--------|-------------------|----------------|
| **Discuss with Architect** | `.cursor/rules/architect.mdc` + `docs/requests/REQUEST-XXX.md` | "Discuss this request. Ask quality questions, then propose ADRs, system design, tech stack, cost/infra, and suggested tasks." |
| **Implement a task (Programmer)** | `.cursor/rules/programmer.mdc` + `tasks/programmer/in-progress/TASK-XXX.md` (or backlog) | "Pick up TASK-XXX and implement it." (AI reads workspace from `ai-context/workspace.md` and stack/conventions.) |
| **Design UI (Designer)** | `.cursor/rules/designer.mdc` + `docs/specs/SPEC-XXX.md` (or the task in `tasks/designer/`) | "Design the UI for this spec/task." |
| **Review a PR** | `.cursor/rules/reviewer.mdc` + `prs/in-review/PR-XXX.md` | "Review this PR." (Code is in workspace; paths in PR are relative to workspace.) |
| **Test a PR** | `.cursor/rules/tester.mdc` + `prs/in-review/PR-XXX.md` | "Test this PR." (Run tests in workspace; report in PR file.) |
| **Architecture only (no request)** | `.cursor/rules/architect.mdc` + `ROADMAP.md` (and `docs/adr/` if needed) | "Propose architecture for [milestone / feature]." |

**Tandem provides the rest:** The rule file tells the AI to read `ai-context/stack.md`, `ai-context/conventions.md`, `ai-context/workspace.md`, and ADRs as needed. You don’t have to open them all manually.

**Optional — agent skills:** If you add files under `.cursor/skills/<role>/` (e.g. `.cursor/skills/programmer/foo.md`), load them in the same session so that role gets extra constraints or knowledge. The rule files reference these; see README.

**What to do next:** After running a script (`request.py`, `new_task.py`, `status.py`), the script prints a short "What to do next" (e.g. discuss with Architect, or open Cursor with X and Y).
