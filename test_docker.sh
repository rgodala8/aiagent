#!/bin/bash
# Test Docker setup

echo "🐳 Testing Docker Setup"
echo "======================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed"
    echo "Install from: https://docs.docker.com/get-docker/"
    exit 1
fi

echo "✅ Docker is installed"
echo ""

# Check if docker-compose is available
if command -v docker-compose &> /dev/null || docker compose version &> /dev/null; then
    echo "✅ Docker Compose is available"
else
    echo "⚠️  Docker Compose not found (using docker compose)"
fi

echo ""
echo "📋 To build and run:"
echo "  docker-compose up -d"
echo ""
echo "📋 To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "📋 To stop:"
echo "  docker-compose down"
