#!/bin/bash
# Quick Docker test script

echo "🐳 Docker Setup Test"
echo "===================="
echo ""

# Check Docker
if command -v docker &> /dev/null; then
    echo "✅ Docker installed: $(docker --version)"
else
    echo "❌ Docker not found"
    echo "   Install: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check docker-compose
if command -v docker-compose &> /dev/null; then
    echo "✅ Docker Compose installed"
elif docker compose version &> /dev/null 2>&1; then
    echo "✅ Docker Compose (plugin) available"
else
    echo "⚠️  Docker Compose not found"
fi

# Check .env
if [ -f .env ]; then
    echo "✅ .env file exists"
else
    echo "⚠️  .env file not found - create it with your API keys"
fi

echo ""
echo "📋 To deploy:"
echo "  docker-compose up -d"
echo ""
echo "📋 To test:"
echo "  curl http://localhost:8000/health"
