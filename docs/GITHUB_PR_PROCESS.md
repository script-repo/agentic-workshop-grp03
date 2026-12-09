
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