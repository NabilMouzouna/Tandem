#!/bin/bash

# ============================================
# new-task.sh — Create a new task from template
# Usage: ./scripts/new-task.sh 007 "Implement auth middleware" feature high
# ============================================

if [ -z "$1" ] || [ -z "$2" ]; then
  echo "Usage: ./scripts/new-task.sh <number> <title> [type] [priority]"
  echo "Example: ./scripts/new-task.sh 007 'Implement auth middleware' feature high"
  exit 1
fi

NUM=$(printf "%03d" "$1")
TITLE="$2"
TYPE="${3:-feature}"
PRIORITY="${4:-medium}"
DATE=$(date '+%Y-%m-%d')
SLUG=$(echo "$TITLE" | tr '[:upper:]' '[:lower:]' | sed 's/ /-/g' | sed 's/[^a-z0-9-]//g')
FILENAME="tasks/backlog/TASK-${NUM}.md"
BRANCH="feature/TASK-${NUM}-${SLUG}"

if [ -f "$FILENAME" ]; then
  echo "❌ Task TASK-${NUM} already exists: $FILENAME"
  exit 1
fi

cat > "$FILENAME" << EOF
# TASK-${NUM}: ${TITLE}

**Status:** backlog
**Priority:** ${PRIORITY}
**Type:** ${TYPE}
**Assigned to:** —
**Branch:** \`${BRANCH}\`
**Created:** ${DATE}
**Sprint:** —

---

## Description

[What needs to be built and why. 2-4 sentences.]

---

## Acceptance Criteria

- [ ] [Specific, testable criterion 1]
- [ ] [Specific, testable criterion 2]
- [ ] Unit tests written for all new logic
- [ ] No TypeScript errors
- [ ] No new lint warnings

---

## References

- \`ai-context/stack.md\`
- \`ai-context/conventions.md\`

---

## Technical Notes

[Hints, gotchas, approach suggestions — or leave empty]

---

## Out of Scope

[What should NOT be done in this ticket]

---

## Definition of Done

- [ ] Code written and follows conventions
- [ ] Tests written and passing
- [ ] PR opened with PR-${NUM}.md
- [ ] No merge conflicts with main
- [ ] Engineering manager approved
EOF

echo "✅ Created: ${FILENAME}"
echo "   Branch:  ${BRANCH}"
echo ""
echo "Next steps:"
echo "  1. Fill in the description and acceptance criteria"
echo "  2. Move to in-progress: mv ${FILENAME} tasks/in-progress/"
echo "  3. Create branch: git checkout -b ${BRANCH}"
echo "  4. Open Cursor with programmer.mdc + this task file"
