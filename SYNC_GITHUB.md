# How to Sync with GitHub

Complete guide for syncing your local repository with GitHub.

## 🚀 Initial Setup (First Time)

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `aiagent` (or your choice)
3. Choose **Public** or **Private**
4. **DO NOT** check "Add a README file" (we already have one)
5. Click **"Create repository"**

### Step 2: Connect Local Repository to GitHub

```bash
# Add GitHub as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/aiagent.git

# Or if you prefer SSH (requires SSH keys setup):
git remote add origin git@github.com:YOUR_USERNAME/aiagent.git
```

### Step 3: Push to GitHub

```bash
# Push your code to GitHub
git push -u origin main

# If you get an error about branch name, try:
git branch -M main
git push -u origin main
```

## 🔄 Daily Sync Workflow

### Pushing Changes to GitHub

When you make changes locally and want to sync to GitHub:

```bash
# 1. Check what changed
git status

# 2. Add your changes
git add .

# Or add specific files:
git add agent.py api_server.py

# 3. Commit with a message
git commit -m "Description of your changes"

# 4. Push to GitHub
git push
```

### Quick One-Liner

```bash
# Add, commit, and push in one go (use carefully!)
git add . && git commit -m "Your message" && git push
```

## 📥 Pulling Changes from GitHub

If you're working from multiple computers or someone else made changes:

```bash
# Pull latest changes
git pull

# Or fetch first to see what changed, then merge
git fetch
git merge origin/main
```

## 🔍 Checking Sync Status

```bash
# See if you're ahead/behind GitHub
git status

# See commit differences
git log HEAD..origin/main  # Commits on GitHub not in local
git log origin/main..HEAD  # Commits local not on GitHub

# See what files differ
git diff origin/main
```

## 🛠️ Common Sync Scenarios

### Scenario 1: You Made Changes Locally

```bash
git add .
git commit -m "Updated agent with new features"
git push
```

### Scenario 2: Changes on GitHub (from another computer)

```bash
git pull
```

### Scenario 3: Both Local and GitHub Have Changes

```bash
# Pull first (this will merge)
git pull

# If there are conflicts, resolve them, then:
git add .
git commit -m "Merged changes"
git push
```

### Scenario 4: Undo Local Changes Before Syncing

```bash
# Discard uncommitted changes
git checkout -- .

# Or discard specific file
git checkout -- agent.py
```

## 📋 Useful Commands

### View Remote Configuration
```bash
# List remotes
git remote -v

# Change remote URL
git remote set-url origin https://github.com/NEW_USERNAME/NEW_REPO.git
```

### Branch Management
```bash
# See current branch
git branch

# Create and switch to new branch
git checkout -b feature-branch

# Push new branch to GitHub
git push -u origin feature-branch
```

### View History
```bash
# View commit history
git log --oneline

# View changes in a file
git log -p agent.py
```

## 🔐 Authentication

### HTTPS (Username/Password)
- GitHub no longer accepts passwords
- Use a **Personal Access Token** instead
- Create one at: https://github.com/settings/tokens

### SSH (Recommended)
```bash
# Check if you have SSH key
ls -al ~/.ssh

# Generate SSH key if needed
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub: https://github.com/settings/keys
# Then use SSH URL for remote
git remote set-url origin git@github.com:YOUR_USERNAME/aiagent.git
```

## 🚨 Troubleshooting

### "Remote origin already exists"
```bash
# Remove existing remote
git remote remove origin

# Add correct remote
git remote add origin YOUR_REPO_URL
```

### "Failed to push - authentication failed"
```bash
# Use Personal Access Token or SSH
# Update remote to SSH:
git remote set-url origin git@github.com:YOUR_USERNAME/aiagent.git
```

### "Updates were rejected"
```bash
# Pull first, then push
git pull --rebase
git push
```

### "Branch name mismatch"
```bash
# Rename branch to main
git branch -M main
git push -u origin main
```

## 📱 Quick Reference Card

```
Daily Workflow:
  git add .                    # Stage changes
  git commit -m "message"      # Commit changes
  git push                     # Push to GitHub

Sync from GitHub:
  git pull                     # Pull latest changes

Check Status:
  git status                   # See what changed
  git log --oneline            # See commit history
```

## 🎯 Best Practices

1. **Commit often** - Small, frequent commits are better
2. **Write clear messages** - "Fixed bug" vs "Fixed email sending issue"
3. **Pull before push** - Always pull if working from multiple places
4. **Don't commit .env** - Already in .gitignore, but double-check
5. **Use branches** - For experimental features

## ✅ Verify Sync

After pushing, verify on GitHub:
1. Go to your repository: `https://github.com/YOUR_USERNAME/aiagent`
2. Check that your latest commit appears
3. Verify files are updated

---

**Need help?** Check your git status with `git status` to see what needs syncing!

