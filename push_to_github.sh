#!/bin/bash
# Quick script to push to GitHub

echo "🚀 Pushing to GitHub"
echo "===================="
echo ""

# Check if remote exists
if git remote get-url origin > /dev/null 2>&1; then
    echo "✅ Remote configured:"
    git remote get-url origin
    echo ""
    read -p "Push to this remote? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 0
    fi
else
    echo "❌ No GitHub remote configured"
    echo ""
    echo "First, create a repository on GitHub:"
    echo "  1. Go to: https://github.com/new"
    echo "  2. Name it: aiagent (or your choice)"
    echo "  3. Don't initialize with README"
    echo "  4. Click 'Create repository'"
    echo ""
    read -p "GitHub username: " username
    read -p "Repository name (default: aiagent): " repo_name
    repo_name=${repo_name:-aiagent}
    
    echo ""
    echo "Adding remote..."
    git remote add origin "https://github.com/$username/$repo_name.git"
    echo "✅ Remote added: https://github.com/$username/$repo_name.git"
fi

echo ""
echo "📤 Pushing to GitHub..."
echo ""

# Try to push
if git push -u origin main 2>&1; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    git remote get-url origin | sed 's/\.git$//' | sed 's|https://github.com/|🌐 View at: https://github.com/|'
else
    echo ""
    echo "❌ Push failed. Common solutions:"
    echo ""
    echo "1. Repository doesn't exist - create it first at https://github.com/new"
    echo "2. Authentication needed:"
    echo "   - Use Personal Access Token (not password)"
    echo "   - Create at: https://github.com/settings/tokens"
    echo "3. Branch name mismatch:"
    echo "   git branch -M main"
    echo "   git push -u origin main"
    echo ""
    echo "4. Try SSH instead:"
    echo "   git remote set-url origin git@github.com:$username/$repo_name.git"
    echo "   git push -u origin main"
fi
