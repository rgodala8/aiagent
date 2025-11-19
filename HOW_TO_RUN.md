# How to Run the AI Agent

## 🚀 Quick Start

### Prerequisites
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install fastapi uvicorn  # For API server
   ```

2. **Set up API keys** (if not already done):
   - Your `.env` file should have:
     ```
     OPENAI_API_KEY=your_key
     ARCADE_API_KEY=your_key
     VAPI_API_KEY=your_key
     ```

## 📋 Running Methods

### Method 1: Run Agent Directly (Simple)

```bash
python3 agent.py
```

This runs the example task from the code.

### Method 2: Interactive Python Session

```python
# Open Python
python3

# Import and use
from agent import chat

# Ask the agent to do something
response = chat("Send an email to test@example.com with subject 'Hello'")
print(response)

# Or make a voice call
response = chat("Call +1234567890 and read a reminder about the meeting")
print(response)
```

### Method 3: API Server (Recommended for Production)

**Start the server:**
```bash
python3 api_server.py
```

Or with uvicorn:
```bash
uvicorn api_server:app --host 0.0.0.0 --port 8000 --reload
```

**Access:**
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

**Use the API:**
```bash
# Using curl
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What tools do you have?"}'

# Using Python
import requests
response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Send an email to test@example.com"}
)
print(response.json())
```

### Method 4: Docker

**Build and run:**
```bash
docker-compose up -d
```

**View logs:**
```bash
docker-compose logs -f
```

**Stop:**
```bash
docker-compose down
```

## 🧪 Testing

### Run Test Suite
```bash
python3 test_suite.py
```

### Quick Test
```bash
python3 test_agent.py
```

## 💡 Example Usage

### Example 1: Send an Email
```python
from agent import chat

response = chat(
    "Send an email to alice@example.com with subject 'Meeting Reminder' "
    "and body 'Don't forget about our meeting tomorrow at 2pm'"
)
print(response)
```

### Example 2: Make a Voice Call
```python
from agent import chat

response = chat(
    "Call +14155550123 and read this script: "
    "'Hello, this is a reminder about your appointment tomorrow at 3pm.'"
)
print(response)
```

### Example 3: Multi-step Task
```python
from agent import chat

response = chat(
    "Call +14155550123 and read the appointment reminder, "
    "then email the transcript to alice@example.com"
)
print(response)
```

## 🔧 Troubleshooting

### "Module not found" Error
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "API key not found" Error
```bash
# Check .env file exists
cat .env

# Or set up keys
python3 setup_keys.py
```

### "Port already in use" (API Server)
```bash
# Use a different port
uvicorn api_server:app --port 8001
```

### Import Errors
```bash
# Make sure you're in the project directory
cd /Users/rityagodala/Desktop/aiagent

# Check Python version (needs 3.9+)
python3 --version
```

## 📊 Verify It's Working

1. **Check agent loads:**
   ```python
   from agent import agent
   print("✅ Agent loaded successfully")
   ```

2. **Test basic query:**
   ```python
   from agent import chat
   response = chat("What tools do you have?")
   print(response)
   ```

3. **Check API server:**
   ```bash
   curl http://localhost:8000/health
   ```

## 🎯 Quick Command Reference

```bash
# Run agent directly
python3 agent.py

# Start API server
python3 api_server.py

# Run tests
python3 test_suite.py

# Docker
docker-compose up -d

# Interactive Python
python3
>>> from agent import chat
>>> chat("Your message here")
```

---

**Ready to run! Start with `python3 agent.py` or `python3 api_server.py`**

