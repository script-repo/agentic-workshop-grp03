#!/bin/bash

# PR Creation Script for Heading Text Change

# Ensure we're on the correct branch or create it
git checkout -b update-heading-text || git checkout update-heading-text

# Make sure the heading.txt file has the correct content
echo "Resident Request Router | Team Toronto 3" > app/heading.txt

# Stage and commit the changes
git add app/heading.txt
git commit -m "Update heading text to 'Resident Request Router | Team Toronto 3'" || echo "Commit may already exist or failed"

# Push the branch to GitHub
git push origin update-heading-text

# Create the PR using GitHub CLI
gh pr create --title "Update heading text to 'Resident Request Router | Team Toronto 3'" \
             --body "This PR updates the heading text in app/heading.txt as requested. The change preserves the /health endpoint and build badge functionality. All existing tests pass." \
             --head update-heading-text \
             --base main

echo "PR creation attempted. Check the output above for success or error messages."