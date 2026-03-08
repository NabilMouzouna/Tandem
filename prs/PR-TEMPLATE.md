# PR-[label]: [Short Title]

**Task:** [label] (e.g. auth-middleware)  
**Branch:** `feature/[label]` → `main`  
**Author:** AI (programmer session)  
**Status:** awaiting-review  
**Assigned reviewer:** —  ← YOU fill this in  
**Opened:** YYYY-MM-DD

---

## What Changed

[2-4 sentences describing what was built. Written for someone with zero context.]

### Files Modified
*(Paths are relative to the workspace; see `ai-context/workspace.md`.)*
- `src/...` — [what changed and why]
- `src/...` — [what changed and why]
- `tests/...` — [what tests were added]

---

## Why These Decisions

[Any non-obvious implementation choices. Reference ADRs where relevant.]

---

## How to Test Manually

```bash
# 1. Pull the branch (use the branch from the PR, e.g. feature/<label>)
git checkout <branch-from-PR>

# 2. Install deps (if changed)
pnpm install

# 3. Run tests
pnpm test

# 4. Manual test steps
# [Specific steps to verify the feature works]
```

---

## Reviewer Checklist

> Reviewer fills this in (reviewer also runs tests)

- [ ] Code matches ticket acceptance criteria
- [ ] No security issues (auth, validation, exposed data)
- [ ] Error handling is correct
- [ ] No hardcoded secrets or environment values
- [ ] Tests cover happy path + failure cases
- [ ] Code follows conventions in `ai-context/conventions.md`

---

## Reviewer Comments

> Reviewer adds structured feedback and test result here after review + testing

**Overall:** —

**Test result:** —

---

## Engineering Manager Decision

- [ ] Approved — merge to main
- [ ] Changes requested — see reviewer comments
- [ ] Rejected — see notes below

**Notes:** —
