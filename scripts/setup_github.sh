#!/usr/bin/env bash
# Creates the GitHub repo, pushes this folder, and opens one issue per week with clickable checkboxes.
# Needs: git, GitHub CLI (https://cli.github.com) and `gh auth login` done once.
# Usage:  ./scripts/setup_github.sh [repo-name] [--public]
set -euo pipefail
cd "$(dirname "$0")/.."

NAME="${1:-google-l4-prep}"
VIS="--private"; [[ "${2:-}" == "--public" ]] && VIS="--public"

command -v gh >/dev/null || { echo "GitHub CLI not found. Install it with: brew install gh   then run: gh auth login"; exit 1; }
gh auth status >/dev/null || { echo "Run 'gh auth login' first."; exit 1; }
USER_LOGIN="$(gh api user --jq .login)"
URL="https://github.com/${USER_LOGIN}/${NAME}"

# Regenerate so calendar events and issues link to your real repo URL
python3 scripts/generate.py --repo-url "$URL"

[[ -d .git ]] || git init -b main
git add -A
git commit -m "Google L4 prep roadmap" >/dev/null || true
gh repo create "$NAME" $VIS --source=. --remote=origin --push

gh label create "week" --color 1f6feb --description "Weekly prep checklist" 2>/dev/null || true
for f in .github/issue-bodies/week-*.md; do
  n="$(basename "$f" .md | sed 's/week-//')"
  theme="$(head -n1 "roadmap/week-${n}.md" | sed 's/^# //')"
  body="$(sed "s#](../blob/main/#](${URL}/blob/main/#g" "$f")"
  gh issue create --title "$theme" --label week --body "$body" >/dev/null
  echo "created issue: $theme"
  sleep 1
done

echo
echo "Done: $URL"
echo "Tick tasks in the issues: $URL/issues?q=label%3Aweek"
echo "Calendar file (with links to your repo): calendar/google-l4-prep.ics"
