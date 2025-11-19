# Syncing GitHub Account with Cursor

Guide to connect your GitHub account to Cursor IDE and sync your repository.

## 🔗 Method 1: GitHub Authentication in Cursor

### Step 1: Open Cursor Settings
1. Press `Cmd + ,` (Mac) or `Ctrl + ,` (Windows/Linux)
2. Search for "GitHub" in settings

### Step 2: Sign in to GitHub
1. Look for "GitHub" or "Source Control" settings
2. Click "Sign in with GitHub" or "Connect GitHub"
3. Authorize Cursor in your browser
4. Grant necessary permissions

### Step 3: Verify Connection
- Check the bottom status bar for GitHub icon
- Or go to Source Control panel (`Cmd + Shift + G`)

## 📤 Method 2: Push Repository to GitHub (Recommended)

This makes your code available on GitHub and accessible in Cursor.

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `aiagent`
3. Choose **Public** or **Private**
4. **DO NOT** initialize with README
5. Click **"Create repository"**

### Step 2: Connect Local Repo to GitHub

```bash
# Add GitHub remote
git remote add origin https://github.com/YOUR_USERNAME/aiagent.git

# Verify it was added
git remote -v
```

### Step 3: Push to GitHub

```bash
# Push your code
git push -u origin main
```

### Step 4: Open in Cursor

1. In Cursor, go to **File > Open Folder**
2. Your local folder is already open, but now it's synced with GitHub
3. Use Cursor's Source Control panel (`Cmd + Shift + G`) to see GitHub integration

## 🔄 Using Cursor's Built-in Git Features

### Source Control Panel
- Press `Cmd + Shift + G` (Mac) or `Ctrl + Shift + G` (Windows)
- See all your changes
- Stage, commit, and push directly from Cursor

### Git Commands in Cursor
1. Open Command Palette: `Cmd + Shift + P` (Mac) or `Ctrl + Shift + P` (Windows)
2. Type "Git" to see all Git commands:
   - `Git: Push`
   - `Git: Pull`
   - `Git: Commit`
   - `Git: Sync`

### Visual Git Integration
- Green indicators = new files
- Orange indicators = modified files
- Git branch name in bottom status bar
- Click branch name to switch branches

## 🔐 Authentication Options

### Option 1: Personal Access Token (HTTPS)
1. Create token: https://github.com/settings/tokens
2. Select scopes: `repo` (full control)
3. Copy token
4. When pushing, use token as password

### Option 2: SSH Keys (Recommended)
```bash
# Check if you have SSH key
ls -al ~/.ssh

# Generate if needed
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub: https://github.com/settings/keys
# Copy public key: cat ~/.ssh/id_ed25519.pub

# Use SSH URL
git remote set-url origin git@github.com:YOUR_USERNAME/aiagent.git
```

## ✅ Quick Setup Script

Run this to set up everything:

```bash
# Make sure you're in the project directory
cd /Users/rityagodala/Desktop/aiagent

# Check if remote exists
if ! git remote get-url origin > /dev/null 2>&1; then
    echo "Enter your GitHub username:"
    read username
    echo "Enter your repository name (default: aiagent):"
    read repo_name
    repo_name=${repo_name:-aiagent}
    
    git remote add origin "https://github.com/$username/$repo_name.git"
    echo "✅ Remote added"
fi

# Push to GitHub
git push -u origin main
```

## 🎯 Cursor-Specific Features

### 1. GitHub Copilot Integration
- If you have GitHub Copilot, it works automatically in Cursor
- Uses your GitHub account for authentication

### 2. GitHub Issues Integration
- View and create issues directly in Cursor
- Command Palette → "GitHub: Open Issue"

### 3. Pull Request Integration
- Create PRs from Cursor
- Review PRs in the editor

### 4. Git Graph Extension
- Install "Git Graph" extension in Cursor
- Visualize your commit history
- See branches and merges

## 🔍 Verify Sync

### Check in Cursor:
1. Open Source Control panel (`Cmd + Shift + G`)
2. Look for "Sync" or "Push" button
3. Check bottom status bar for branch name

### Check on GitHub:
1. Visit: `https://github.com/YOUR_USERNAME/aiagent`
2. Verify all files are there
3. Check commit history matches

## 🚨 Troubleshooting

### "Authentication failed" in Cursor
- Use Personal Access Token instead of password
- Or set up SSH keys

### "Remote origin already exists"
```bash
# Check current remote
git remote -v

# Update if needed
git remote set-url origin https://github.com/NEW_USERNAME/NEW_REPO.git
```

### Cursor not showing Git changes
- Reload window: `Cmd + Shift + P` → "Reload Window"
- Check if folder is a git repository: `git status`

### Push rejected
```bash
# Pull first, then push
git pull --rebase
git push
```

## 📱 Quick Commands Reference

```bash
# Check remote
git remote -v

# Add remote
git remote add origin https://github.com/USERNAME/REPO.git

# Push to GitHub
git push -u origin main

# Pull from GitHub
git pull

# Check status
git status
```

## 🎉 After Syncing

Once synced, you can:
- ✅ Push/pull from Cursor's UI
- ✅ See commit history in Cursor
- ✅ Create branches and PRs
- ✅ Use GitHub Copilot (if subscribed)
- ✅ Access your code from anywhere

---

**Need help?** Check Cursor's documentation or GitHub's authentication guide.

