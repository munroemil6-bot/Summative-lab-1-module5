#!/usr/bin/env bash
set -e
REPO_URL="https://github.com/munroemil6-bot/Summative-lab-1-module5.git"
if [ -z "$(git status --porcelain)" ]; then
  echo "No changes to commit."
else
  git add .
  git commit -m "Add inventory Flask app, UI, CLI, tests, and deployment helpers"
fi
if git remote | grep -q origin; then
  git remote remove origin || true
fi
git remote add origin "$REPO_URL"
echo "Pushing to origin main (you may be prompted for credentials)..."
git push -u origin main
