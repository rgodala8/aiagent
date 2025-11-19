#!/bin/bash
# Setup script to connect GitHub with Cursor

echo "🔗 GitHub + Cursor Setup"
echo "========================"
echo ""

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Not a git repository. Run: git init"
    exit 1
fi

# Check if remote exists
if git remote get-url origin > /dev/null 2>&1; then
    echo "✅ GitHub remote already configured:"
    git remote get-url origin
    echo ""
    read -p "Update remote? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "GitHub username: " username
        read -p "Repository name (default: aiagent): " repo_name
        repo_name=${repo_name:-aiagent}
        git remote set-url origin "https://github.com/$username/$repo_name.git"
        echo "✅ Remote updated"
    fi
else
    echo "📝 Setting up GitHub remote..."
    read -p "GitHub username: " username
    read -p "Repository name (default: aiagent): " repo_name
    repo_name=${repo_name:-aiagent}
    
    git remote add origin "https://github.com/$username/$repo_name.git"
    echo "✅ Remote added"
fi

echo ""
echo "📤 Pushing to GitHub..."
if git push -u origin main 2>&1; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo ""
    echo "🌐 Repository: https://github.com/$username/$repo_name"
    echo ""
    echo "📋 Next steps in Cursor:"
    echo "   1. Open Source Control: Cmd+Shift+G (Mac) or Ctrl+Shift+G (Windows)"
    echo "   2. You should see GitHub integration"
    echo "   3. Use Cursor's Git UI to commit and push"
else
    echo ""
    echo "⚠️  Push failed. Common issues:"
    echo "   - Repository doesn't exist on GitHub (create it first)"
    echo "   - Authentication needed (use Personal Access Token)"
    echo "   - Branch name mismatch (try: git branch -M main)"
    echo ""
    echo "Create repository at: https://github.com/new"
fi
