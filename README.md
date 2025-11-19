# AI Agent - Built in <100 Lines of Code

A powerful AI agent built with LlamaIndex, Arcade, and Vapi that can send emails and make voice calls. This project demonstrates how to build a production-ready AI agent quickly.

## 🚀 Features

- **Email Integration**: Send emails via Arcade (Gmail integration)
- **Voice Calls**: Make phone calls using Vapi
- **GPT-4o-mini**: Powered by OpenAI's latest model
- **Multi-step Reasoning**: Handles complex, multi-step tasks
- **REST API**: FastAPI server for easy integration
- **Docker Support**: Containerized deployment ready

## 📋 Prerequisites

- Python 3.9+
- OpenAI API key
- Arcade API key (for Gmail)
- Vapi API key (for voice calls)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/aiagent.git
   cd aiagent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install fastapi uvicorn  # For API server
   ```

3. **Set up API keys**
   ```bash
   # Copy the template
   cp config_template.txt .env
   
   # Edit .env with your API keys
   nano .env
   ```
   
   Or use the interactive setup:
   ```bash
   python3 setup_keys.py
   ```

## 🧪 Testing

### Run Test Suite
```bash
python3 test_suite.py
```

### Manual Testing
```bash
python3 test_agent.py
```

### Test Individual Components
```python
from agent import chat
response = chat("What tools do you have?")
print(response)
```

## 🚀 Quick Start

### Option 1: Direct Usage
```bash
python3 agent.py
```

### Option 2: API Server (Recommended)
```bash
# Start the API server
python3 api_server.py

# Or with uvicorn
uvicorn api_server:app --host 0.0.0.0 --port 8000 --reload
```

Visit http://localhost:8000/docs for interactive API documentation.

### Option 3: Docker
```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f
```

## 📡 API Usage

### Chat Endpoint
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Send an email to test@example.com"}'
```

### Python Client
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "What can you do?"}
)
print(response.json()["response"])
```

## 📁 Project Structure

```
aiagent/
├── agent.py              # Main agent implementation
├── api_server.py         # FastAPI server
├── test_suite.py         # Comprehensive tests
├── test_agent.py         # Simple test script
├── setup_keys.py         # Interactive API key setup
├── requirements.txt      # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose setup
├── .env                  # API keys (not in git)
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── DEPLOYMENT.md         # Deployment guide
```

## 🏗️ Architecture

- **LlamaIndex**: Agent orchestration and tool management
- **OpenAI GPT-4o-mini**: Reasoning and task planning
- **Arcade**: Gmail/Calendar/Docs integration
- **Vapi**: Voice call capabilities
- **FastAPI**: REST API wrapper

## 📚 Documentation

- [Deployment Guide](DEPLOYMENT.md) - Comprehensive deployment instructions
- [Setup Guide](SETUP.md) - API key setup instructions

## 🔒 Security

- Never commit `.env` files
- Use environment variables in production
- Enable HTTPS in production
- Consider adding API authentication

## 🚢 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions including:
- Local deployment
- Docker deployment
- Cloud platforms (Railway, Render, Heroku, AWS, GCP)
- Monitoring and health checks

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built following the guide: "HOW TO EASILY BUILD AN AI AGENT IN <100 LINES OF CODE"
- Uses [LlamaIndex](https://www.llamaindex.ai/) for agent orchestration
- Powered by [OpenAI](https://openai.com/)
- Integrations via [Arcade](https://arcade.chat) and [Vapi](https://vapi.ai)

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ in under 100 lines of core code**

