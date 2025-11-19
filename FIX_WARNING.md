# Fix urllib3/OpenSSL Warning

## ⚠️ Warning (Not an Error)

You're seeing this warning:
```
NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+, currently the 'ssl' module is compiled with 'LibreSSL 2.8.3'
```

**This is just a warning - your agent still works!** It's a common issue on macOS.

## ✅ Solutions

### Option 1: Ignore It (Recommended)
The warning doesn't affect functionality. Your agent works fine with it.

### Option 2: Suppress the Warning

**Method A: Filter in Python**
```python
import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='urllib3')
```

**Method B: Run with warning filter**
```bash
python3 -W ignore::UserWarning agent.py
```

**Method C: Set environment variable**
```bash
export PYTHONWARNINGS="ignore::UserWarning"
python3 agent.py
```

### Option 3: Downgrade urllib3 (Not Recommended)
```bash
pip install 'urllib3<2.0'
```
This might break other packages, so not recommended.

## 🎯 Quick Fix for Clean Output

Create a wrapper script `run_agent.py`:
```python
import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='urllib3')

from agent import chat

if __name__ == "__main__":
    response = chat(
        "Call +14155550123 and read the appointment reminder, "
        "then email the transcript to alice@example.com"
    )
    print(response)
```

Then run:
```bash
python3 run_agent.py
```

## 💡 Best Practice

Just ignore the warning - it doesn't affect your agent's functionality. The warning appears because macOS uses LibreSSL instead of OpenSSL, but everything still works.

---

**TL;DR: It's just a warning, your agent works fine!**

