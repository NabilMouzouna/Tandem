#!/bin/bash

# ============================================
# status.sh — Morning standup in your terminal
# Run: ./scripts/status.sh
# ============================================

BOLD='\033[1m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
RESET='\033[0m'

TASKS_BACKLOG="tasks/backlog"
TASKS_WIP="tasks/in-progress"
TASKS_DONE="tasks/done"
PRS_WAITING="prs/awaiting-review"
PRS_REVIEW="prs/in-review"
PRS_MERGED="prs/merged"

echo ""
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo -e "${BOLD}  📋 PROJECT STATUS — $(date '+%Y-%m-%d %H:%M')${RESET}"
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""

# --- TASKS ---
echo -e "${BOLD}TASKS${RESET}"

backlog_count=$(ls "$TASKS_BACKLOG"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')
wip_count=$(ls "$TASKS_WIP"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')
done_count=$(ls "$TASKS_DONE"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')

echo -e "  ${YELLOW}⏳ Backlog:     ${backlog_count} tasks${RESET}"
echo -e "  ${BLUE}🔨 In Progress: ${wip_count} tasks${RESET}"
echo -e "  ${GREEN}✅ Done:        ${done_count} tasks${RESET}"

if [ "$wip_count" -gt 0 ]; then
  echo ""
  echo -e "  ${BOLD}Active:${RESET}"
  for f in "$TASKS_WIP"/*.md; do
    [[ "$f" == *TEMPLATE* ]] && continue
    name=$(basename "$f" .md)
    echo -e "    → ${name}"
  done
fi

echo ""

# --- PRs ---
echo -e "${BOLD}PULL REQUESTS${RESET}"

waiting_count=$(ls "$PRS_WAITING"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')
review_count=$(ls "$PRS_REVIEW"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')
merged_count=$(ls "$PRS_MERGED"/*.md 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')

if [ "$waiting_count" -gt 0 ]; then
  echo -e "  ${RED}🚨 Needs your attention (assign reviewer/tester):${RESET}"
  for f in "$PRS_WAITING"/*.md; do
    [[ "$f" == *TEMPLATE* ]] && continue
    name=$(basename "$f" .md)
    echo -e "    → ${name}"
  done
else
  echo -e "  ${GREEN}✅ No PRs waiting for assignment${RESET}"
fi

echo -e "  ${YELLOW}👀 In Review:   ${review_count} PRs${RESET}"
echo -e "  ${GREEN}🚀 Merged:       ${merged_count} PRs${RESET}"

echo ""

# --- OPEN QUESTIONS ---
echo -e "${BOLD}OPEN QUESTIONS IN SPECS${RESET}"
open_q=$(grep -r "\- \[ \]" docs/specs/ 2>/dev/null | grep -v TEMPLATE | wc -l | tr -d ' ')
if [ "$open_q" -gt 0 ]; then
  echo -e "  ${RED}⚠️  ${open_q} unanswered question(s) in specs${RESET}"
  grep -r "\- \[ \]" docs/specs/ 2>/dev/null | grep -v TEMPLATE | while read line; do
    file=$(echo $line | cut -d: -f1)
    question=$(echo $line | cut -d: -f2-)
    echo -e "    ${YELLOW}$(basename $file)${RESET}: $question"
  done
else
  echo -e "  ${GREEN}✅ No open questions${RESET}"
fi

echo ""
echo -e "${BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo ""
