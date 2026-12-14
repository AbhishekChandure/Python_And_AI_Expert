#!/usr/bin/env bash
# Session helper: one branch and one PR per dashboard session.
#   ./scripts/session.sh start python/py02-revisit-python-fundamentals
#   ./scripts/session.sh finish
#   ./scripts/session.sh cleanup        (after you merge on GitHub)
set -euo pipefail

REPO_URL="https://github.com/AbhishekChandure/Python_And_AI_Expert"
BRANCH_RE='^(python|dsa|ai-ml|genai|revision|projects)/[a-z0-9]+-[a-z0-9-]+$'

cd "$(git rev-parse --show-toplevel)"

tracked_changes() { ! git diff --quiet || ! git diff --cached --quiet; }

case "${1:-}" in
  start)
    branch="${2:-}"
    if [[ ! "$branch" =~ $BRANCH_RE ]]; then
      echo "Usage: $0 start <track>/<id>-<slug>"
      echo "Copy the exact command from the dashboard, e.g. python/py02-revisit-python-fundamentals"
      exit 1
    fi
    if tracked_changes; then
      echo "You have uncommitted changes. Commit or stash them first."
      exit 1
    fi
    git switch main
    git pull --ff-only
    git switch -c "$branch"
    if [[ "$branch" != projects/* ]]; then
      mkdir -p "$branch"
      echo "Ready. Work in: $branch/"
    else
      echo "Ready. Build inside the project's folder under projects/ (for example projects/expense-tracker/)."
    fi
    ;;

  finish)
    branch="$(git branch --show-current)"
    if [[ "$branch" == "main" ]]; then
      echo "You're on main. Start a session branch first."
      exit 1
    fi
    if tracked_changes || [[ -n "$(git ls-files --others --exclude-standard)" ]]; then
      echo "Uncommitted work. Commit it first:  git add -A && git commit -m \"<id>: <what you did>\""
      exit 1
    fi
    if command -v ruff >/dev/null; then ruff check . || { echo "Fix ruff errors first."; exit 1; }; fi
    if command -v pytest >/dev/null; then pytest || [ $? -eq 5 ] || { echo "Tests fail. Fix them first."; exit 1; }; fi
    git push -u origin "$branch"
    id="${branch#*/}"; id="${id%%-*}"
    echo
    echo "Open this to create the PR (title must start with \"$id: \"):"
    echo "  $REPO_URL/compare/main...$branch?expand=1"
    ;;

  cleanup)
    git switch main
    git pull --ff-only
    git fetch --prune
    for b in $(git for-each-ref --format '%(refname:short) %(upstream:track)' refs/heads | awk '$2=="[gone]"{print $1}'); do
      git branch -D "$b"
    done
    echo "main is up to date and merged branches are deleted."
    ;;

  *)
    sed -n '2,6p' "$0"
    exit 1
    ;;
esac
