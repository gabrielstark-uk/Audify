#!/bin/bash

# Audify Application Runner
# This script starts both the backend Flask server and frontend React app

set -e

echo "=================================="
echo "  Starting Audify Application"
echo "=================================="

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "Error: Must run from the Audify root directory"
    exit 1
fi

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "Shutting down Audify..."
    kill $BACKEND_PID 2>/dev/null || true
    kill $FRONTEND_PID 2>/dev/null || true
    exit 0
}

trap cleanup SIGINT SIGTERM

# Start backend server
echo "Starting Flask backend server on port 5000..."
cd backend
python app.py &
BACKEND_PID=$!
cd ..

# Give backend time to start
sleep 3

# Check if backend is running
if ! kill -0 $BACKEND_PID 2>/dev/null; then
    echo "Error: Backend failed to start"
    exit 1
fi

echo "✓ Backend server started (PID: $BACKEND_PID)"

# Start frontend development server
echo "Starting React frontend on port 3000..."
cd frontend/react
npm run dev &
FRONTEND_PID=$!
cd ../..

# Give frontend time to start
sleep 3

# Check if frontend is running
if ! kill -0 $FRONTEND_PID 2>/dev/null; then
    echo "Error: Frontend failed to start"
    kill $BACKEND_PID 2>/dev/null || true
    exit 1
fi

echo "✓ Frontend server started (PID: $FRONTEND_PID)"

echo ""
echo "=================================="
echo "  Audify is now running!"
echo "=================================="
echo ""
echo "Backend API:  http://localhost:5000"
echo "Frontend App: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"
echo ""

# Wait for either process to exit
wait $BACKEND_PID $FRONTEND_PID
