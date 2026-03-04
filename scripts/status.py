#!/usr/bin/env python3
"""
Project status — tasks and PRs by role/folder.
Run from repo root: python scripts/status.py
Uses only stdlib. Works on Windows, Linux, macOS.
"""

import os
from pathlib import Path
from datetime import datetime

# Assume repo root is parent of scripts/
REPO_ROOT = Path(__file__).resolve().parent.parent
TASKS_ROOT = REPO_ROOT / "tasks"
PRS_ROOT = REPO_ROOT / "prs"
SPECS_ROOT = REPO_ROOT / "docs" / "specs"

ROLES = ["unassigned", "programmer", "architect", "designer", "tester", "reviewer"]
TASK_STAGES = ["backlog", "in-progress", "done"]
PR_STAGES = ["awaiting-review", "in-review", "merged"]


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


def main() -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    print()
    print("=" * 40)
    print(f"  PROJECT STATUS - {now}")
    print("=" * 40)
    print()

    # --- TASKS (nested by role) ---
    print("TASKS")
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

    print(f"  ---")
    print(f"  Backlog:     {total_backlog} tasks")
    print(f"  In Progress: {total_wip} tasks")
    print(f"  Done:        {total_done} tasks")

    # Active (in-progress) task names
    for role in ROLES:
        ip_path = TASKS_ROOT / role / "in-progress"
        names = list_md_files(ip_path)
        for name in names:
            print(f"    -> {name} ({role})")
    print()

    # --- PRs ---
    print("PULL REQUESTS")
    waiting = list_md_files(PRS_ROOT / "awaiting-review")
    in_rev = count_md_files(PRS_ROOT / "in-review")
    merged = count_md_files(PRS_ROOT / "merged")
    if waiting:
        print("  Needs your attention (assign reviewer/tester):")
        for name in waiting:
            print(f"    -> {name}")
    else:
        print("  No PRs waiting for assignment")
    print(f"  In Review:   {in_rev} PRs")
    print(f"  Merged:      {merged} PRs")
    print()

    # --- Open questions in specs ---
    print("OPEN QUESTIONS IN SPECS")
    open_q = 0
    if SPECS_ROOT.is_dir():
        for f in SPECS_ROOT.rglob("*.md"):
            if "TEMPLATE" in f.name.upper():
                continue
            try:
                text = f.read_text(encoding="utf-8")
                open_q += text.count("- [ ]")
            except Exception:
                pass
    if open_q > 0:
        print(f"  {open_q} unchecked item(s) in specs")
    else:
        print("  No open questions")
    print()
    # --- What to do next (brief) ---
    print("NEXT STEP")
    if total_wip > 0:
        for role in ROLES:
            ip_path = TASKS_ROOT / role / "in-progress"
            names = list_md_files(ip_path)
            if names:
                print(f"  -> Work on {names[0]}: load .cursor/rules/{role}.mdc + tasks/{role}/in-progress/{names[0]}.md")
                break
        else:
            print("  -> See SESSION-CHEATSHEET: docs/SESSION-CHEATSHEET.md")
    elif waiting:
        print("  -> Assign reviewer/tester in PR file, then move to prs/in-review/")
    elif total_backlog > 0:
        print("  -> Pick a task from tasks/<role>/backlog/; move to in-progress and open with that role's rule")
    else:
        print("  -> Create a request: python scripts/request.py  |  Or a task: python scripts/new_task.py")
    print()
    print("=" * 40)
    print()


if __name__ == "__main__":
    main()
