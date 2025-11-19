# Docker Deployment Guide

## 🐳 Quick Start

### Prerequisites
- Docker installed: https://docs.docker.com/get-docker/
- Docker Compose (usually included with Docker Desktop)

### Step 1: Set Up Environment Variables

Create a `.env` file:
```bash
OPENAI_API_KEY=your_openai_key
ARCADE_API_KEY=your_arcade_key
VAPI_API_KEY=your_vapi_key
```

### Step 2: Build and Run

```bash
# Build and start the container
docker-compose up -d

# View logs
docker-compose logs -f

# Check status
docker-compose ps
```

### Step 3: Test

```bash
# Health check
curl http://localhost:8000/health

# Or open in browser
open http://localhost:8000/docs
```

## 📋 Docker Commands

### Build
```bash
docker-compose build
```

### Start
```bash
docker-compose up -d
```

### Stop
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f
```

### Restart
```bash
docker-compose restart
```

### Rebuild (after code changes)
```bash
docker-compose up -d --build
```

## 🔍 Troubleshooting

### Port Already in Use
```bash
# Change port in docker-compose.yml
ports:
  - "8001:8000"  # Use 8001 instead of 8000
```

### Container Won't Start
```bash
# Check logs
docker-compose logs

# Check if .env file exists
ls -la .env
```

### Rebuild from Scratch
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

## ☁️ Cloud Deployment

### Railway
1. Connect GitHub repository
2. Add environment variables in dashboard
3. Deploy automatically

### Render
1. Create new Web Service
2. Connect GitHub repo
3. Set build command: `docker-compose build`
4. Set start command: `docker-compose up`
5. Add environment variables

### AWS ECS / Fargate
```bash
# Build and push to ECR
docker build -t ai-agent .
docker tag ai-agent:latest YOUR_ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-agent:latest
docker push YOUR_ACCOUNT.dkr.ecr.REGION.amazonaws.com/ai-agent:latest
```

### Google Cloud Run
```bash
# Build and deploy
gcloud builds submit --tag gcr.io/PROJECT-ID/ai-agent
gcloud run deploy ai-agent \
  --image gcr.io/PROJECT-ID/ai-agent \
  --platform managed \
  --region us-central1 \
  --set-env-vars OPENAI_API_KEY=xxx,ARCADE_API_KEY=xxx,VAPI_API_KEY=xxx
```

## ✅ Health Checks

The container includes automatic health checks:
- Checks `/health` endpoint every 30 seconds
- Automatically restarts if unhealthy
- Built-in curl for healthcheck

## 🔒 Security Notes

- Never commit `.env` file
- Use secrets management in production
- Update CORS settings for production
- Consider adding authentication

---

**Your Docker setup is ready to deploy!**

