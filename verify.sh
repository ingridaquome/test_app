#!/bin/bash

# Build the docker image
echo "Building neonsnake image..."
docker build -t neonsnake . || exit 1

# Stop and remove any existing container with the same name
docker rm -f neonsnake-container 2>/dev/null

# Run the container on port 8080
echo "Starting container on port 8080..."
docker run -d --name neonsnake-container -p 8080:80 neonsnake || exit 1

# Wait for Nginx to start
echo "Waiting for Nginx to start..."
sleep 2

# Curl the page and check for the title
echo "Verifying deployment..."
RESPONSE=$(curl -s http://localhost:8080)

# Kill the container
docker rm -f neonsnake-container

# Check if the title is present
if echo "$RESPONSE" | grep -q '<title>NEON SNAKE DOJO</title>'; then
    echo "DEPLOYMENT_VERIFIED_SUCCESS"
    exit 0
else
    echo "DEPLOYMENT_FAILED"
    exit 1
fi
