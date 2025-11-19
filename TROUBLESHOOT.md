# Troubleshooting GitHub Push Errors

## Common Errors and Solutions

### Error: "Repository not found" or 404 Error Page

**Cause:** The repository doesn't exist on GitHub yet.

**Solution:**
1. Go to https://github.com/new
2. Create a repository named `aiagent`
3. **IMPORTANT:** Do NOT initialize with README, .gitignore, or license
4. Click "Create repository"
5. Then try pushing again

### Error: "Authentication failed" or "Permission denied"

**Solution 1: Use Personal Access Token (HTTPS)**
```bash
# Switch to HTTPS
git remote set-url origin https://github.com/rgodala8/aiagent.git

# Create token at: https://github.com/settings/tokens
# When pushing, use token as password
git push -u origin main
```

**Solution 2: Use SSH (Recommended)**
```bash
# Switch to SSH
git remote set-url origin git@github.com:rgodala8/aiagent.git

# Make sure SSH key is added to GitHub
# View key: cat ~/.ssh/id_ed25519.pub
# Add at: https://github.com/settings/keys

# Then push
git push -u origin main
```

### Error: "Remote origin already exists"

**Solution:**
```bash
# Check current remote
git remote -v

# Update it
git remote set-url origin https://github.com/rgodala8/aiagent.git
# Or
git remote set-url origin git@github.com:rgodala8/aiagent.git
```

### Error: "Branch name mismatch"

**Solution:**
```bash
# Rename branch to main
git branch -M main

# Push
git push -u origin main
```

### Error: "Updates were rejected"

**Solution:**
```bash
# If repository was initialized with files on GitHub
git pull --rebase origin main
git push -u origin main
```

## Step-by-Step Fix

### If Repository Doesn't Exist:

1. **Create it:**
   - Go to: https://github.com/new
   - Name: `aiagent`
   - **DO NOT** check any initialization options
   - Create repository

2. **Push:**
   ```bash
   git push -u origin main
   ```

### If Authentication Issues:

**Option A: Personal Access Token**
1. Create token: https://github.com/settings/tokens
2. Select scope: `repo`
3. Copy token
4. Use as password when pushing

**Option B: SSH**
1. View public key: `cat ~/.ssh/id_ed25519.pub`
2. Add to GitHub: https://github.com/settings/keys
3. Use SSH URL: `git remote set-url origin git@github.com:rgodala8/aiagent.git`
4. Push: `git push -u origin main`

## Quick Diagnostic Commands

```bash
# Check remote
git remote -v

# Check branch
git branch

# Check status
git status

# Check commits
git log --oneline -5

# Test SSH connection
ssh -T git@github.com
```

## Still Having Issues?

Share the exact error message and I can help troubleshoot!

