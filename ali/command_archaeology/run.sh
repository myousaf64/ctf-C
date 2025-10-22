#!/bin/bash
# Quick start script for Command Archaeology challenge

echo "==================================="
echo "Command Archaeology CTF Challenge"
echo "==================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed!"
    echo "Please install Docker first: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is available
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null 2>&1; then
    echo "❌ Docker Compose is not installed!"
    echo "Please install Docker Compose first"
    exit 1
fi

echo "🐳 Starting Docker containers..."
echo ""

# Use docker-compose or docker compose based on what's available
if command -v docker-compose &> /dev/null; then
    docker-compose up --build -d
else
    docker compose up --build -d
fi

# Wait for the service to be ready
echo ""
echo "⏳ Waiting for service to be ready..."
sleep 3

# Check if the service is accessible
if curl -s -f http://localhost:8087 > /dev/null 2>&1; then
    echo ""
    echo "✅ Challenge is running!"
    echo ""
    echo "🌐 Access the challenge at: http://localhost:8087"
    echo ""
    echo "📚 Quick tips:"
    echo "  - Read the on-screen instructions"
    echo "  - Use the 'Get Hint' button if stuck"
    echo "  - Check README.md for more information"
    echo "  - The flag format is: 42BCN{...}"
    echo ""
    echo "🛑 To stop the challenge:"
    if command -v docker-compose &> /dev/null; then
        echo "  docker-compose down"
    else
        echo "  docker compose down"
    fi
    echo ""
else
    echo ""
    echo "⚠️  Service started but not responding yet"
    echo "Please wait a few more seconds and try accessing:"
    echo "http://localhost:8087"
    echo ""
fi
