#!/usr/bin/env python3
"""
Project status — tasks and PRs by role/folder.
Run from repo root: python scripts/status.py
Uses rich for formatted output when available; falls back to plain text.
"""

from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parent.parent
TASKS_ROOT = REPO_ROOT / "tasks"
PRS_ROOT = REPO_ROOT / "prs"
SPECS_ROOT = REPO_ROOT / "docs" / "specs"

ROLES = ["unassigned", "programmer", "architect", "designer", "reviewer"]
TASK_STAGES = ["backlog", "in-progress", "done"]
PR_STAGES = ["awaiting-review", "in-review", "merged"]


def _use_rich() -> bool:
    try:
        import rich  # noqa: F401
        return True
    except ImportError:
        return False


def count_md_files(dir_path: Path, exclude_template: bool = True) -> int:
    if not dir_path.is_dir():
        return 0
    n = 0
    for f in dir_path.iterdir():
        if f.suffix == ".md" and f.is_file():
            if exclude_template and "TEMPLATE" in f.name.upper():
                continue
            n += 1
    return n


def list_md_files(dir_path: Path, exclude_template: bool = True) -> list[str]:
    if not dir_path.is_dir():
        return []
    out = []
    for f in sorted(dir_path.iterdir()):
        if f.suffix == ".md" and f.is_file():
            if exclude_template and "TEMPLATE" in f.name.upper():
                continue
            out.append(f.stem)
    return out


def _run_rich(now: str) -> None:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich import box
    from rich.text import Text

    console = Console()

    # Header
    console.print()
    console.print(
        Panel(
            Text("PROJECT STATUS", style="bold white"),
            subtitle=now,
            border_style="blue",
            box=box.ROUNDED,
            padding=(0, 2),
        )
    )
    console.print()

    # --- TASKS ---
    task_table = Table(
        title="Tasks by role",
        box=box.ROUNDED,
        header_style="bold cyan",
        show_header=True,
        expand=False,
    )
    task_table.add_column("Role", style="dim", no_wrap=True)
    task_table.add_column("Backlog", justify="right", style="yellow")
    task_table.add_column("In progress", justify="right", style="blue")
    task_table.add_column("Done", justify="right", style="green")

    total_backlog = total_wip = total_done = 0
    in_progress_items: list[tuple[str, str]] = []

    for role in ROLES:
        role_path = TASKS_ROOT / role
        if not role_path.is_dir():
            continue
        bl = count_md_files(role_path / "backlog")
        ip = count_md_files(role_path / "in-progress")
        dn = count_md_files(role_path / "done")
        total_backlog += bl
        total_wip += ip
        total_done += dn
        if bl or ip or dn:
            task_table.add_row(role, str(bl), str(ip), str(dn))
        for name in list_md_files(role_path / "in-progress"):
            in_progress_items.append((name, role))

    task_table.add_row(
        "[bold]Total[/bold]",
        f"[bold]{total_backlog}[/bold]",
        f"[bold]{total_wip}[/bold]",
        f"[bold]{total_done}[/bold]",
        style="dim",
    )
    console.print(task_table)

    if in_progress_items:
        console.print()
        ip_table = Table(
            title="Active (in progress)",
            box=box.SIMPLE,
            show_header=True,
            header_style="bold",
            expand=False,
        )
        ip_table.add_column("Task", style="cyan")
        ip_table.add_column("Role", style="dim")
        for name, role in in_progress_items:
            ip_table.add_row(name, role)
        console.print(ip_table)

    console.print()

    # --- PRs ---
    waiting = list_md_files(PRS_ROOT / "awaiting-review")
    in_rev = count_md_files(PRS_ROOT / "in-review")
    merged = count_md_files(PRS_ROOT / "merged")

    pr_table = Table(
        title="Pull requests",
        box=box.ROUNDED,
        header_style="bold cyan",
        show_header=True,
        expand=False,
    )
    pr_table.add_column("Stage", style="dim")
    pr_table.add_column("Count", justify="right")
    pr_table.add_row("Awaiting review", str(len(waiting)))
    pr_table.add_row("In review", str(in_rev))
    pr_table.add_row("Merged", str(merged))
    console.print(pr_table)

    if waiting:
        console.print()
        console.print(Panel(
            "\n".join(f"  → {name}" for name in waiting),
            title="[bold yellow]Needs reviewer[/bold yellow] — pick from prs/awaiting-review/",
            border_style="yellow",
            box=box.ROUNDED,
        ))
    console.print()

    # --- Specs open questions ---
    open_q = 0
    if SPECS_ROOT.is_dir():
        for f in SPECS_ROOT.rglob("*.md"):
            if "TEMPLATE" in f.name.upper():
                continue
            try:
                open_q += f.read_text(encoding="utf-8").count("- [ ]")
            except Exception:
                pass

    if open_q > 0:
        console.print(Panel(
            f"{open_q} unchecked item(s) in specs",
            title="Open questions (specs)",
            border_style="dim",
            box=box.ROUNDED,
        ))
        console.print()

    # --- Next step ---
    if total_wip > 0:
        name, role = in_progress_items[0]
        next_step = (
            f"Work on [bold cyan]{name}[/bold cyan] ({role}):\n"
            f"  Load [dim].cursor/rules/{role}.mdc[/dim] + [dim]tasks/{role}/in-progress/{name}.md[/dim]"
        )
    elif waiting:
        next_step = (
            "Assign reviewer in the PR file.\n"
            "  Reviewer reads [dim]tasks/reviewer/[/dim] and [dim]prs/awaiting-review/[/dim], then moves PR to [dim]prs/in-review/[/dim] when done."
        )
    elif total_backlog > 0:
        next_step = (
            "Pick a task from [dim]tasks/<role>/backlog/[/dim].\n"
            "  When starting: mark in-progress and move the task to [dim]tasks/<role>/in-progress/[/dim]; open with that role's rule."
        )
    else:
        next_step = (
            "Create a request: [dim]python scripts/request.py[/dim]\n"
            "  Or a task: [dim]python scripts/new_task.py[/dim]"
        )

    console.print(
        Panel(
            next_step,
            title="[bold green]Next step[/bold green]",
            border_style="green",
            box=box.ROUNDED,
            padding=(0, 2),
        )
    )
    console.print()


def _run_plain(now: str) -> None:
    print()
    print("=" * 50)
    print(f"  PROJECT STATUS — {now}")
    print("=" * 50)
    print()

    total_backlog = total_wip = total_done = 0
    for role in ROLES:
        role_path = TASKS_ROOT / role
        if not role_path.is_dir():
            continue
        bl = count_md_files(role_path / "backlog")
        ip = count_md_files(role_path / "in-progress")
        dn = count_md_files(role_path / "done")
        total_backlog += bl
        total_wip += ip
        total_done += dn
        if bl or ip or dn:
            print(f"  [{role}] backlog: {bl}  in-progress: {ip}  done: {dn}")

    print("  ---")
    print(f"  Backlog: {total_backlog}  |  In progress: {total_wip}  |  Done: {total_done}")
    for role in ROLES:
        for name in list_md_files(TASKS_ROOT / role / "in-progress"):
            print(f"    → {name} ({role})")
    print()

    waiting = list_md_files(PRS_ROOT / "awaiting-review")
    in_rev = count_md_files(PRS_ROOT / "in-review")
    merged = count_md_files(PRS_ROOT / "merged")
    print("PRs:  Awaiting review:", len(waiting), " |  In review:", in_rev, " |  Merged:", merged)
    if waiting:
        for name in waiting:
            print(f"    → {name}")
    print()

    open_q = 0
    if SPECS_ROOT.is_dir():
        for f in SPECS_ROOT.rglob("*.md"):
            if "TEMPLATE" in f.name.upper():
                continue
            try:
                open_q += f.read_text(encoding="utf-8").count("- [ ]")
            except Exception:
                pass
    if open_q:
        print(f"Open questions (specs): {open_q}")
    print("Next step: run with rich installed for details (pip install -r scripts/requirements.txt)")
    print("=" * 50)
    print()


def main() -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if _use_rich():
        _run_rich(now)
    else:
        _run_plain(now)


if __name__ == "__main__":
    main()
