# Instructions to Create PR for GitHub PR Process Changes

Due to environment restrictions, you'll need to create the PR manually through GitHub's web interface. Here are the exact steps:

## Changes Summary

The following files have been modified/added locally and need to be included in the PR:

1. **README.md** - Added a section pointing to the GitHub PR process documentation
2. **docs/GITHUB_PR_PROCESS.md** - New documentation file explaining the PR process
3. **scripts/create-pr.sh** - Helper script for PR creation

## Manual PR Creation Steps

1. Go to https://github.com/script-repo/agentic-workshop-grp03

2. Click on the "Pull requests" tab

3. Click the "New pull request" button

4. Change the base repository to `script-repo/agentic-workshop-grp03` if it's not already selected

5. Change the base branch to `main` (or the appropriate target branch)

6. Change the compare branch to `update-heading-text`

7. Fill in the PR details:
   - **Title**: "Add GitHub PR process documentation and helper script"
   - **Description**: 
     ```
     This PR adds documentation and tooling to help workshop participants create Pull Requests.
     
     Changes include:
     - Added GitHub PR process documentation in docs/GITHUB_PR_PROCESS.md
     - Created a helper script for PR creation in scripts/create-pr.sh
     - Updated README.md with PR creation instructions
     ```

8. Click "Create pull request"

## Content for Files

Here are the file contents that need to be added/changed:

### README.md (add to end of file)
```markdown
## Creating Pull Requests

To contribute changes to this repository, please follow the [GitHub PR Process](docs/GITHUB_PR_PROCESS.md).

In summary:
1. Create a feature branch from `main`
2. Make your changes and commit them
3. Push your branch to GitHub
4. Create a Pull Request through the GitHub web interface
```

### docs/GITHUB_PR_PROCESS.md (create new file)
```markdown
# GitHub PR Process for One City Workshop

Due to the secure nature of this workshop environment, GitHub authentication is handled automatically. Follow these steps to create Pull Requests:

## Standard Git Workflow

1. Create your feature branch:
   ```
   git checkout -b feature-or-fix-name
   ```

2. Make your changes:
   ```
   # Implement your changes
   git add .
   git commit -m "Description of changes"
   ```

3. Push your branch:
   ```
   git push origin feature-or-fix-name
   ```

4. The environment will automatically handle authentication when pushing to GitHub.

## Creating a Pull Request

After pushing your branch, you can create a PR either through:

### Option A: GitHub Web Interface
1. Navigate to: https://github.com/script-repo/agentic-workshop-grp03
2. You should see a prompt to create a PR for your recently pushed branch
3. Click "Compare & pull request"
4. Add appropriate title and description
5. Submit the PR

### Option B: Using GitHub CLI (if available)
```
gh pr create --title "Your PR Title" --body "Description of changes"
```

## Notes on Authentication

Authentication tokens are managed by the workshop environment automatically.
- Do not attempt to manually configure personal access tokens
- The credential helper is already configured to work with the environment's authentication system
- Git operations requiring authentication should work seamlessly within the workshop

## Branch Naming Convention

Use descriptive branch names:
- feature/add-user-authentication
- fix/contact-form-validation
- docs/update-readme

This helps maintain clarity in the repository history.
```

### scripts/create-pr.sh (create new file)
```bash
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
```