#!/bin/bash
# Quick sync script for GitHub

echo "🔄 Syncing with GitHub..."
echo ""

# Check if remote exists
if ! git remote get-url origin > /dev/null 2>&1; then
    echo "❌ No remote 'origin' configured"
    echo ""
    echo "Run this first:"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/aiagent.git"
    exit 1
fi

# Show current status
echo "📊 Current status:"
git status -s
echo ""

# Check if there are changes
if [ -z "$(git status -s)" ]; then
    echo "✅ No local changes to commit"
else
    read -p "📝 Commit message (or press Enter to skip): " commit_msg
    if [ ! -z "$commit_msg" ]; then
        git add .
        git commit -m "$commit_msg"
        echo "✅ Changes committed"
    fi
fi

# Push to GitHub
echo ""
echo "📤 Pushing to GitHub..."
if git push; then
    echo ""
    echo "✅ Successfully synced with GitHub!"
    echo "🌐 View at: $(git remote get-url origin | sed 's/\.git$//')"
else
    echo ""
    echo "❌ Push failed. Try: git pull first"
fi
