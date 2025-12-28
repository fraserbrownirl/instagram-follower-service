#!/bin/bash
# Deployment script for Instagram Follower Count Microservice

set -e

echo "🚀 Instagram Follower Count Microservice - Deployment Helper"
echo "============================================================"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Git not initialized. Run: git init"
    exit 1
fi

# Check current branch
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "main")
echo "📦 Current branch: $CURRENT_BRANCH"
echo ""

# Check if remote exists
if git remote get-url origin &>/dev/null; then
    REMOTE_URL=$(git remote get-url origin)
    echo "✅ Git remote found: $REMOTE_URL"
    echo ""
    echo "Pushing to GitHub..."
    git push -u origin $CURRENT_BRANCH
    echo ""
    echo "✅ Code pushed to GitHub!"
    echo ""
    echo "📋 Next steps for Render deployment:"
    echo "1. Go to https://dashboard.render.com"
    echo "2. Click 'New +' → 'Web Service'"
    echo "3. Connect your GitHub account"
    echo "4. Select repository: $(basename $(pwd))"
    echo "5. Render will auto-detect settings from render.yaml"
    echo "6. Click 'Create Web Service'"
    echo ""
    echo "Your service will be available at:"
    echo "https://instagram-follower-service.onrender.com"
else
    echo "⚠️  No GitHub remote configured"
    echo ""
    echo "To set up GitHub repository:"
    echo "1. Create a new repository on GitHub.com"
    echo "2. Run: git remote add origin YOUR_GITHUB_REPO_URL"
    echo "3. Run: git push -u origin $CURRENT_BRANCH"
    echo ""
    echo "Or install GitHub CLI and run:"
    echo "  gh repo create instagram-follower-service --public --source=. --remote=origin --push"
fi

