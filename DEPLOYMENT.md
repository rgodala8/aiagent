# Deployment Guide

This guide covers multiple ways to test and deploy your AI Agent.

## 📋 Table of Contents

1. [Testing](#testing)
2. [Local Deployment](#local-deployment)
3. [Docker Deployment](#docker-deployment)
4. [Cloud Deployment](#cloud-deployment)
5. [API Usage](#api-usage)

---

## 🧪 Testing

### Run Test Suite

```bash
# Run comprehensive test suite
python3 test_suite.py
```

### Manual Testing

```bash
# Test the agent directly
python3 agent.py

# Or use the test script
python3 test_agent.py
```

### Test Individual Components

```python
# Test in Python REPL
python3
>>> from agent import chat
>>> response = chat("What tools do you have?")
>>> print(response)
```

---

## 🖥️ Local Deployment

### Option 1: Direct Python Execution

```bash
# Run the agent script
python3 agent.py
```

### Option 2: API Server (Recommended)

```bash
# Install FastAPI dependencies
pip install fastapi uvicorn

# Run the API server
python3 api_server.py

# Or use uvicorn directly
uvicorn api_server:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

### Test the API

```bash
# Using curl
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What tools do you have?"}'

# Using Python
python3 -c "
import requests
response = requests.post('http://localhost:8000/chat', 
  json={'message': 'What tools do you have?'})
print(response.json())
"
```

---

## 🐳 Docker Deployment

### Build and Run

```bash
# Build the Docker image
docker build -t ai-agent .

# Run the container
docker run -p 8000:8000 --env-file .env ai-agent
```

### Using Docker Compose

```bash
# Start the service
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the service
docker-compose down
```

### Environment Variables in Docker

Make sure your `.env` file is in the same directory, or pass environment variables:

```bash
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key \
  -e ARCADE_API_KEY=your_key \
  -e VAPI_API_KEY=your_key \
  ai-agent
```

---

## ☁️ Cloud Deployment

### Option 1: Railway

1. Install Railway CLI: `npm i -g @railway/cli`
2. Login: `railway login`
3. Initialize: `railway init`
4. Deploy: `railway up`

### Option 2: Render

1. Create a new Web Service
2. Connect your GitHub repository
3. Set build command: `pip install -r requirements.txt && pip install fastapi uvicorn`
4. Set start command: `uvicorn api_server:app --host 0.0.0.0 --port $PORT`
5. Add environment variables in the dashboard

### Option 3: Heroku

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name

# Set environment variables
heroku config:set OPENAI_API_KEY=your_key
heroku config:set ARCADE_API_KEY=your_key
heroku config:set VAPI_API_KEY=your_key

# Deploy
git push heroku main
```

### Option 4: AWS EC2 / Lightsail

```bash
# SSH into your instance
ssh user@your-instance

# Clone repository
git clone your-repo-url
cd aiagent

# Install dependencies
pip3 install -r requirements.txt
pip3 install fastapi uvicorn

# Run with systemd (create /etc/systemd/system/ai-agent.service)
sudo systemctl start ai-agent
sudo systemctl enable ai-agent
```

### Option 5: Google Cloud Run

```bash
# Install gcloud CLI
gcloud builds submit --tag gcr.io/PROJECT-ID/ai-agent
gcloud run deploy ai-agent \
  --image gcr.io/PROJECT-ID/ai-agent \
  --platform managed \
  --region us-central1 \
  --set-env-vars OPENAI_API_KEY=xxx,ARCADE_API_KEY=xxx,VAPI_API_KEY=xxx
```

---

## 📡 API Usage

### Endpoints

#### POST `/chat`
Send a message to the agent.

**Request:**
```json
{
  "message": "Send an email to test@example.com",
  "conversation_id": "optional-id"
}
```

**Response:**
```json
{
  "response": "I'll send that email for you...",
  "conversation_id": "optional-id",
  "status": "success"
}
```

#### GET `/health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

#### GET `/tools`
List available tools.

**Response:**
```json
{
  "tools": [
    {
      "name": "send_email",
      "description": "Send an email through Arcade Gmail",
      "parameters": ["to", "subject", "body"]
    }
  ]
}
```

### Example Client Code

#### Python
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "What can you do?"}
)
print(response.json()["response"])
```

#### JavaScript/Node.js
```javascript
const response = await fetch('http://localhost:8000/chat', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ message: 'What can you do?' })
});
const data = await response.json();
console.log(data.response);
```

#### cURL
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What can you do?"}'
```

---

## 🔒 Security Considerations

1. **API Keys**: Never commit `.env` files to version control
2. **CORS**: Update CORS settings in `api_server.py` for production
3. **Rate Limiting**: Consider adding rate limiting for production
4. **Authentication**: Add API key authentication for production use
5. **HTTPS**: Always use HTTPS in production

---

## 📊 Monitoring

### Health Checks

```bash
# Check health
curl http://localhost:8000/health

# Check root endpoint
curl http://localhost:8000/
```

### Logs

```bash
# Docker logs
docker-compose logs -f

# Systemd logs
journalctl -u ai-agent -f
```

---

## 🚀 Quick Start Checklist

- [ ] API keys configured in `.env`
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Tests passing (`python3 test_suite.py`)
- [ ] API server running (`python3 api_server.py`)
- [ ] Health check passing (`curl http://localhost:8000/health`)
- [ ] Test API call successful

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000
# Kill it or use a different port
uvicorn api_server:app --port 8001
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### API Key Issues
```bash
# Verify .env file exists and has correct keys
cat .env
# Test loading
python3 -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('OPENAI_API_KEY')[:10])"
```

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [LlamaIndex Documentation](https://docs.llamaindex.ai/)

