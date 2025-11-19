# Quick Start - Run the Agent

## 🚨 Common Error: Wrong Directory

If you see:
```
can't open file '/Users/rityagodala/agent.py': [Errno 2] No such file or directory
```

**Solution:** You need to navigate to the project folder first!

## ✅ Correct Steps

### Step 1: Navigate to the folder
```bash
cd ~/Desktop/aiagent
```

Or full path:
```bash
cd /Users/rityagodala/Desktop/aiagent
```

### Step 2: Verify you're in the right place
```bash
pwd
# Should show: /Users/rityagodala/Desktop/aiagent

ls
# Should show: agent.py, api_server.py, etc.
```

### Step 3: Run the agent
```bash
python3 agent.py
```

## 📋 Complete Command Sequence

Copy and paste these commands one by one:

```bash
# Navigate to project
cd ~/Desktop/aiagent

# Verify location
pwd

# List files (should see agent.py)
ls

# Run the agent
python3 agent.py
```

## 🎯 Quick One-Liner

Or do it all at once:
```bash
cd ~/Desktop/aiagent && python3 agent.py
```

## 💡 Tip

Always check you're in the right folder before running:
```bash
pwd
ls agent.py  # Should show the file, not an error
```

---

**Remember: Always `cd` to the project folder first!**

