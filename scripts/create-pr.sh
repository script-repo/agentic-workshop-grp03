#!/bin/bash
# PR Creation Helper Script
# This script helps with the PR creation process in the workshop environment

set -e  # Exit on any error

echo "GitHub PR Creation Helper"
echo "=========================="

# Check if we're in the right repository
if ! git remote -v | grep -q "script-repo/agentic-workshop-grp03"; then
    echo "Error: This script should be run in the agentic-workshop-grp03 repository"
    exit 1
fi

# Ensure we have changes to commit
if [[ -z "$(git status --porcelain)" ]]; then
    echo "No changes detected. Please make some changes before creating a PR."
    exit 1
fi

# Get branch name
CURRENT_BRANCH=$(git rev-parse --abbrev-ref HEAD)
echo "Current branch: $CURRENT_BRANCH"

# If we're on main, suggest creating a feature branch
if [[ "$CURRENT_BRANCH" == "main" ]]; then
    echo ""
    echo "You're currently on the main branch."
    echo "Enter a name for your feature branch (e.g., feature/new-feature):"
    read FEATURE_BRANCH
    
    if [[ -z "$FEATURE_BRANCH" ]]; then
        echo "Branch name cannot be empty."
        exit 1
    fi
    
    git checkout -b "$FEATURE_BRANCH"
    CURRENT_BRANCH="$FEATURE_BRANCH"
fi

# Commit changes
echo ""
echo "Staging and committing changes..."
git add .
echo "Enter a commit message:"
read COMMIT_MESSAGE

if [[ -z "$COMMIT_MESSAGE" ]]; then
    COMMIT_MESSAGE="Update files"
fi

git commit -m "$COMMIT_MESSAGE"

# Push to origin
echo ""
echo "Pushing branch $CURRENT_BRANCH to origin..."
git push origin "$CURRENT_BRANCH"

echo ""
echo "Successfully pushed to GitHub!"
echo ""
echo "Next steps:"
echo "1. Visit https://github.com/script-repo/agentic-workshop-grp03"
echo "2. You should see a prompt to create a Pull Request for branch: $CURRENT_BRANCH"
echo "3. Click 'Compare & pull request'"
echo "4. Add a descriptive title and detailed description"
echo "5. Submit your Pull Request"

echo ""
echo "PR creation process completed."