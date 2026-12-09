# Manual PR Creation Instructions

Since we can't automatically create a PR in this environment due to permission restrictions, please follow these manual steps to create your PR:

## PR Details

**Repository:** https://github.com/script-repo/agentic-workshop-grp03
**Branch:** update-heading-text
**Target Branch:** main

## Steps to Create the PR Manually

1. Go to https://github.com/script-repo/agentic-workshop-grp03

2. Click on the "Pull requests" tab

3. Click the "New pull request" button

4. Make sure the base repository is `script-repo/agentic-workshop-grp03`

5. Set the base branch to `main`

6. Set the compare branch to `update-heading-text`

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

## What You'll Find in This PR

The PR contains these new files:
- `PR_CREATION_INSTRUCTIONS.md` - Detailed instructions for creating PRs
- `create_pr.sh` - A helper script for PR creation
- `0001-Update-heading-text-to-Resident-Request-Router-Team-.patch` - A patch file 

And modifications to:
- `README.md` - With added PR creation instructions
- `docs/GITHUB_PR_PROCESS.md` - New documentation file
- `scripts/create-pr.sh` - Helper script

Once you've created the PR, please share the URL in the GitHub interface so others can review and merge it.