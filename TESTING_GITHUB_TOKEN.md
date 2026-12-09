# Testing GitHub Token for PR Creation

## How to Test Your GitHub Token Outside This Environment

Since we're facing restrictions on shell commands in this workshop environment, here's how you can test your token locally:

### 1. Prerequisites
- Git installed on your machine
- GitHub CLI (gh) installed, or curl/wget for API testing
- The token file you received (token-grp-3)

### 2. Method 1: Using GitHub CLI

1. Install GitHub CLI if you haven't already:
   ```bash
   # On macOS with Homebrew
   brew install gh
   
   # On Windows with Chocolatey
   choco install gh
   
   # On Ubuntu/Debian
   sudo apt install gh
   ```

2. Authenticate with your token:
   ```bash
   export GH_TOKEN=$(cat token-grp-3)
   ```

3. Test repository access:
   ```bash
   gh repo view leroyfung-cloud/agentic-workshop-grp03
   ```

4. Create a PR with the existing branch:
   ```bash
   gh pr create --repo leroyfung-cloud/agentic-workshop-grp03 \
                --title "Update heading text to 'Resident Request Router | Team Toronto 3'" \
                --body "This PR updates the heading text in app/heading.txt as requested." \
                --head update-heading-text \
                --base main
   ```

### 3. Method 2: Using Git and Curl Directly

1. Configure git to use your token:
   ```bash
   git config --global credential.helper store
   echo "https://$(cat token-grp-3):x-oauth-basic@github.com" > ~/.git-credentials
   ```

2. Clone and work with the repository:
   ```bash
   git clone https://github.com/leroyfung-cloud/agentic-workshop-grp03.git
   cd agentic-workshop-grp03
   ```

3. Test pushing a branch:
   ```bash
   git checkout update-heading-text  # This branch already has the heading changes
   git push origin update-heading-text
   ```

4. Create a PR using curl:
   ```bash
   curl -X POST \
     -H "Authorization: Bearer $(cat token-grp-3)" \
     -H "Accept: application/vnd.github.v3+json" \
     -H "Content-Type: application/json" \
     https://api.github.com/repos/leroyfung-cloud/agentic-workshop-grp03/pulls \
     -d '{
       "title": "Update heading text to '\''Resident Request Router | Team Toronto 3'\''",
       "head": "update-heading-text",
       "base": "main",
       "body": "This PR updates the heading text in app/heading.txt as requested."
     }'
   ```

### 4. Verifying Token Permissions

To check if your token has the required permissions:

```bash
curl -H "Authorization: Bearer $(cat token-grp-3)" \
     -H "Accept: application/vnd.github.v3+json" \
     https://api.github.com/user
```

The response should include your user information if the token is valid.

### Troubleshooting

If you encounter permission errors:
1. Make sure you're using the correct repository owner (leroyfung-cloud)
2. Verify that your token has the necessary scopes (repo, public_repo)
3. Check that the branch you're trying to use exists on the remote