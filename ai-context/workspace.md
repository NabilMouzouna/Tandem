# Workspace (your app codebase)

The **Tandem repo** holds process only: tasks, PRs, rules, ADRs, specs.  
The **workspace** is where your actual app code lives. All implementation, dependencies, and builds happen there.

Set the path below. It can be relative to the Tandem repo root or an absolute path.

**Default:** If you don't change it, Tandem assumes a sibling folder named `app` (i.e. `../app`). Create that folder and run your app's init there (e.g. `pnpm create`, `npm init`), or set any other path you prefer.

---

**Path:** `../app`

---

- **Relative path:** Resolved from the Tandem repo root (where this file lives). Examples: `../app`, `../my-project`, `../../code/my-app`.
- **Absolute path:** Use a full path if you prefer, e.g. `C:/projects/my-app` or `/home/you/projects/my-app`.

AI roles that write or review code (programmer, reviewer, tester) read this file and use this path as the root of the codebase. Branches and file paths in tasks/PRs are relative to the workspace.
