#!/usr/bin/env python3
"""
Create a task interactively: title, description, acceptance criteria, type, priority, assignee.
If assignee is left blank, infers role from title/description (e.g. "make the button work" -> programmer)
and places the task in tasks/<role>/backlog/. Non-interactive (CLI) mode still supported.
"""

import re
import sys
from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parent.parent
TASKS_ROOT = REPO_ROOT / "tasks"
ROLES = ["programmer", "architect", "designer", "reviewer"]
STAGES = ["backlog", "in-progress", "done"]


def _print(msg: str, style: str = "") -> None:
    try:
        from rich.console import Console
        from rich.panel import Panel
        c = Console()
        if style == "panel":
            c.print(Panel(msg, title="[bold]Tandem — New task[/bold]", border_style="blue"))
        elif style == "success":
            c.print(Panel(msg, title="[green]Created[/green]", border_style="green"))
        elif style == "next":
            c.print(Panel(msg, title="[yellow]What to do next[/yellow]", border_style="yellow"))
        else:
            c.print(msg)
    except Exception:
        print(msg)


def _prompt(prompt: str, default: str = "") -> str:
    try:
        from rich.prompt import Prompt
        return Prompt.ask(f"[bold blue]{prompt}[/bold blue]", default=default or "").strip()
    except Exception:
        s = input(f"{prompt} ").strip()
        return s or default


def _prompt_multiline(prompt: str, default: str = "") -> str:
    print(f"{prompt} (end with a line containing only a dot .)")
    if default:
        print(f"(Default below; press Enter to accept or type to replace)")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == ".":
            break
        lines.append(line)
    return "\n".join(lines).strip() or default


def slugify(title: str) -> str:
    s = title.lower().strip()
    s = re.sub(r"[^a-z0-9\s-]", "", s)
    s = re.sub(r"[-\s]+", "-", s)
    return s.strip("-") or "task"


def infer_role(title: str, description: str) -> str:
    text = (title + " " + description).lower()
    if any(w in text for w in ["design", "ui ", "ux ", "mockup", "screen layout", "figma", "wireframe"]):
        return "designer"
    if any(w in text for w in ["adr", "architecture", "system design", "tech stack", "decision record"]):
        return "architect"
    if any(w in text for w in ["review", "pr review", "code review"]):
        return "reviewer"
    return "programmer"


def unique_slug(base_slug: str, directory: Path) -> str:
    """Return base_slug or base_slug-2, base_slug-3, ... so the file doesn't exist."""
    candidate = base_slug
    n = 1
    while (directory / f"{candidate}.md").exists():
        n += 1
        candidate = f"{base_slug}-{n}"
    return candidate


def run_interactive() -> None:
    _print("Create a new task. You can fill everything in one run; assignee and folder are inferred if omitted.", "panel")
    title = _prompt("Title (short)", "New task")
    if not title:
        title = "New task"
    description = _prompt_multiline("Description (what to build and why)", "[What needs to be built and why. 2-4 sentences.]")
    if not description:
        description = "[What needs to be built and why. 2-4 sentences.]"
    ac_lines = _prompt_multiline("Acceptance criteria (one per line; we'll add checkboxes)", "- [ ] Criterion 1\n- [ ] Criterion 2")
    if not ac_lines.strip():
        ac_lines = "- [ ] [Criterion 1]\n- [ ] [Criterion 2]"
    if not ac_lines.strip().startswith("-"):
        ac_lines = "\n".join("- [ ] " + line for line in ac_lines.splitlines() if line.strip())
    task_type = _prompt("Type (feature | bug | refactor | chore | spike)", "feature")
    priority = _prompt("Priority (low | medium | high | critical)", "medium")
    assignee = _prompt("Assigned to (programmer | architect | designer | reviewer; leave blank to infer)", "")
    if assignee and assignee not in ROLES:
        assignee = infer_role(title, description)
    if not assignee:
        assignee = infer_role(title, description)
        _print(f"Inferred role: {assignee} (from title/description)")

    slug = slugify(title)
    out_dir = TASKS_ROOT / assignee / "backlog"
    out_dir.mkdir(parents=True, exist_ok=True)
    label = unique_slug(slug, out_dir)
    branch = f"feature/{label}"
    date = datetime.now().strftime("%Y-%m-%d")
    filepath = out_dir / f"{label}.md"

    if filepath.exists():
        _print(f"Task already exists: {filepath}. Use a different number or move the existing file.")
        return

    body = f"""# {label}: {title}

**Status:** backlog
**Priority:** {priority}
**Type:** {task_type}
**Assigned to:** {assignee}
**Branch:** `{branch}`
**Created:** {date}
**Sprint:** —

---

## Description

{description}

---

## Acceptance Criteria

{ac_lines}
- [ ] Unit tests written for all new logic (if applicable)
- [ ] No new lint warnings

---

## References

- `ai-context/stack.md`
- `ai-context/conventions.md`

---

## Technical Notes

[Optional: hints, approach suggestions]

---

## Out of Scope

[What should NOT be done in this ticket]

---

## Definition of Done

- [ ] Code written and follows conventions
- [ ] Tests written and passing
- [ ] PR opened with prs/awaiting-review/PR-{label}.md
- [ ] No merge conflicts with main
- [ ] Engineering manager approved
"""

    filepath.write_text(body, encoding="utf-8")
    _print(f"Created: {filepath}\n  Branch: {branch}", "success")
    next_steps = (
        f"1. Task is in [bold]tasks/{assignee}/backlog/[/bold]. When starting: mark status in-progress and move to tasks/{assignee}/in-progress/.\n"
        f"2. Create branch in workspace: [bold]git checkout -b {branch}[/bold]\n"
        f"3. Open Cursor with [bold].cursor/rules/{assignee}.mdc[/bold] and this task file. Tell the AI: \"Pick up {label} and implement it.\""
    )
    _print(next_steps.replace("[bold]", "").replace("[/bold]", ""), "next")


def run_cli() -> None:
    if len(sys.argv) < 3:
        print("Usage: python scripts/new_task.py <title> [type] [priority] [role]")
        print("       python scripts/new_task.py   (interactive: fill all details, role inferred)")
        print('Example: python scripts/new_task.py "Implement auth middleware" feature high programmer')
        sys.exit(1)
    title = sys.argv[1]
    task_type = sys.argv[2] if len(sys.argv) > 2 else "feature"
    priority = sys.argv[3] if len(sys.argv) > 3 else "medium"
    assignee = sys.argv[4] if len(sys.argv) > 4 else "programmer"
    if assignee not in ROLES:
        assignee = "programmer"
    slug = slugify(title)
    out_dir = TASKS_ROOT / assignee / "backlog"
    out_dir.mkdir(parents=True, exist_ok=True)
    label = unique_slug(slug, out_dir)
    branch = f"feature/{label}"
    date = datetime.now().strftime("%Y-%m-%d")
    filepath = out_dir / f"{label}.md"
    if filepath.exists():
        print(f"Task already exists: {filepath}")
        sys.exit(1)
    body = f"""# {label}: {title}

**Status:** backlog
**Priority:** {priority}
**Type:** {task_type}
**Assigned to:** {assignee}
**Branch:** `{branch}`
**Created:** {date}
**Sprint:** —

---

## Description

[What needs to be built and why. 2-4 sentences.]

---

## Acceptance Criteria

- [ ] [Criterion 1]
- [ ] [Criterion 2]
- [ ] Unit tests written for all new logic
- [ ] No new lint warnings

---

## References

- `ai-context/stack.md`
- `ai-context/conventions.md`

---

## Technical Notes

[Optional]

---

## Out of Scope

[What should NOT be done]

---

## Definition of Done

- [ ] Code written and follows conventions
- [ ] Tests written and passing
- [ ] PR opened with prs/awaiting-review/PR-{label}.md
- [ ] No merge conflicts with main
- [ ] Engineering manager approved
"""
    filepath.write_text(body, encoding="utf-8")
    print(f"Created: {filepath}")
    print(f"  Branch: {branch}")
    print(f"  Next: when starting, mark in-progress and move to tasks/{assignee}/in-progress/; open .cursor/rules/{assignee}.mdc + this task in Cursor.")


def main() -> None:
    if len(sys.argv) >= 2 and not sys.argv[1].isdigit():
        run_cli()
    else:
        run_interactive()


if __name__ == "__main__":
    main()
