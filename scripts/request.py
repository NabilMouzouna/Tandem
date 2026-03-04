#!/usr/bin/env python3
"""
Create a client/product request to discuss with the Architect.
Interactive: prompts for title and description, then creates docs/requests/REQUEST-NNN.md
and prints what to do next (discuss with Architect).
"""

import sys
from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parent.parent
REQUESTS_DIR = REPO_ROOT / "docs" / "requests"


def _out(msg: str, style: str = "") -> None:
    try:
        from rich.console import Console
        from rich.panel import Panel
        from rich.markdown import Markdown
        c = Console()
        if style == "panel":
            c.print(Panel(msg, title="[bold]Tandem[/bold]", border_style="blue"))
        elif style == "success":
            c.print(Panel(msg, title="[green]Done[/green]", border_style="green"))
        elif style == "next":
            c.print(Panel(msg, title="[yellow]What to do next[/yellow]", border_style="yellow"))
        else:
            c.print(msg)
    except Exception:
        print(msg)


def _prompt(prompt: str, default: str = "") -> str:
    try:
        from rich.prompt import Prompt
        return Prompt.ask(f"[bold blue]{prompt}[/bold blue]", default=default or "")
    except Exception:
        s = input(f"{prompt} ").strip()
        return s or default


def _prompt_multiline(prompt: str) -> str:
    print(f"{prompt} (end with a line containing only a dot .)")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == ".":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def next_request_number() -> int:
    REQUESTS_DIR.mkdir(parents=True, exist_ok=True)
    n = 1
    for f in REQUESTS_DIR.glob("REQUEST-*.md"):
        if "TEMPLATE" in f.name:
            continue
        try:
            num = int(f.stem.split("-")[1])
            n = max(n, num + 1)
        except (IndexError, ValueError):
            pass
    return n


def main() -> None:
    _out(
        "Create a new **client/product request** to discuss with the Architect.\n"
        "You will enter a short title and the request description.",
        "panel"
    )
    title = _prompt("Short title or product name", "New request")
    if not title:
        title = "New request"
    _out("Request description (what to build, for whom, key constraints). End with a line containing only a dot (.)")
    body = _prompt_multiline("Paste or type the description:")
    if not body:
        body = "[Describe the product or feature request here. You can edit this file before discussing with the Architect.]"

    num = next_request_number()
    num_str = f"{num:03d}"
    request_id = f"REQUEST-{num_str}"
    date = datetime.now().strftime("%Y-%m-%d")
    filepath = REQUESTS_DIR / f"{request_id}.md"

    content = f"""# {request_id}: {title}

**Created:** {date}
**Status:** draft
**Discuss with:** Architect (then Engineering Manager approves)

---

## Client / product description

{body}

---

## Architect notes (after discussion)

[Architect fills: clarifying questions answered, assumptions, scope. Engineering Manager can add approval.]

---

## Next outputs (from Architect)

- [ ] ADR(s) in `docs/adr/`
- [ ] System design / tech stack in `ai-context/stack.md` (or linked doc)
- [ ] Cost & infra notes (in this file or `docs/adr/`)
- [ ] Suggested tasks (list for approval; create via `python scripts/new_task.py` interactive or batch)
"""

    filepath.write_text(content, encoding="utf-8")

    _out(f"Request saved: {filepath}", "success")
    next_steps = (
        "1. Open Cursor and load:\n"
        f"   - .cursor/rules/architect.mdc\n"
        f"   - docs/requests/{request_id}.md\n\n"
        "2. Tell the Architect: \"Discuss this request: docs/requests/" + request_id + ".md. "
        "Ask quality questions, then propose ADRs, system design, tech stack, cost/infra, and suggested tasks.\"\n\n"
        "3. After the Architect suggests tasks, approve or create them with:\n"
        "   python scripts/new_task.py (interactive)"
    )
    _out(next_steps, "next")


if __name__ == "__main__":
    main()
