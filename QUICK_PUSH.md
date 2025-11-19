# Quick Push to GitHub

## 🚀 Fastest Way

### Step 1: Create Repository on GitHub
1. Go to: **https://github.com/new**
2. Repository name: `aiagent` (or your choice)
3. Choose **Public** or **Private**
4. **DO NOT** check "Add a README file"
5. Click **"Create repository"**

### Step 2: Push Your Code

**Replace `YOUR_USERNAME` with your actual GitHub username:**

```bash
# Add GitHub remote
git remote add origin https://github.com/YOUR_USERNAME/aiagent.git

# Push to GitHub
git push -u origin main
```

## 🔐 Authentication

When prompted for credentials:

### Option 1: Personal Access Token (Recommended)
1. Create token: https://github.com/settings/tokens
2. Select scope: `repo` (full control)
3. Copy the token
4. Use token as **password** (username is your GitHub username)

### Option 2: SSH (No password prompts)
```bash
# Use SSH URL instead
git remote set-url origin git@github.com:YOUR_USERNAME/aiagent.git
git push -u origin main
```

## ✅ Verify

After pushing, visit:
- `https://github.com/YOUR_USERNAME/aiagent`

You should see all your files and commits!

## 🆘 Troubleshooting

### "Repository not found"
- Make sure you created the repository on GitHub first
- Check the username and repository name are correct

### "Authentication failed"
- Use Personal Access Token (not password)
- Or set up SSH keys

### "Branch name mismatch"
```bash
git branch -M main
git push -u origin main
```

### "Remote origin already exists"
```bash
# Check current remote
git remote -v

# Update it
git remote set-url origin https://github.com/YOUR_USERNAME/aiagent.git
```

