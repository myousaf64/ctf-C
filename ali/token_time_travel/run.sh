#!/bin/bash

# Token Time Travel - Run Script
# Starts the challenge using Docker Compose

set -e

echo "🚀 Starting Token Time Travel Challenge..."
echo "=========================================="

# Check if docker compose is available
if ! command -v docker &> /dev/null; then
    echo "❌ Error: docker is not installed"
    echo "Please install docker first"
    exit 1
fi

# Build and start the container
echo "📦 Building Docker image..."
docker compose build

echo "🏃 Starting container..."
docker compose up -d

# Wait for service to be ready
echo "⏳ Waiting for service to start..."
sleep 3

# Check if service is running
if curl -s http://localhost:8088/ > /dev/null; then
    echo ""
    echo "✅ Challenge is ready!"
    echo "=========================================="
    echo "🌐 Access the challenge at: http://localhost:8088"
    echo "📚 Read admin/hints.md if you get stuck (organizers only)"
    echo "📖 Check admin/writeup.md for the complete solution"
    echo ""
    echo "To view logs: docker compose logs -f"
    echo "To stop: docker compose down"
    echo "=========================================="
else
    echo ""
    echo "⚠️  Service might still be starting..."
    echo "Check logs with: docker compose logs -f"
fi
