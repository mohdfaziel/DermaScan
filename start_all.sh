#!/bin/bash

# DermaScan - Start All Services (Linux/Mac)

echo "=================================="
echo "Starting DermaScan Services"
echo "=================================="

# Function to check if port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo "⚠️  Port $1 is already in use!"
        return 1
    fi
    return 0
}

# Check if all ports are available
echo "Checking ports..."
check_port 3000 || exit 1
check_port 5000 || exit 1
check_port 8000 || exit 1

echo "✓ All ports available"
echo ""

# Start Backend Server
echo "Starting Backend Server..."
cd server
npm start &
BACKEND_PID=$!
cd ..

sleep 2

# Start ML Service
echo "Starting ML Service..."
cd ml_service
source venv/bin/activate
python app.py &
ML_PID=$!
cd ..

sleep 2

# Start Frontend
echo "Starting Frontend..."
cd client
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "=================================="
echo "✅ All Services Started!"
echo "=================================="
echo "Frontend: http://localhost:3000"
echo "Backend: http://localhost:5000"
echo "ML Service: http://localhost:8000"
echo "=================================="
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for user interrupt
trap "kill $BACKEND_PID $ML_PID $FRONTEND_PID; exit" INT
wait
