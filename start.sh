#!/bin/bash
# Startup script for Supply Chain Disruption Predictor

echo "Starting Supply Chain Disruption Predictor..."

# Activate virtual environment
cd "$(dirname "$0")"
source venv/bin/activate

# Create logs directory
mkdir -p logs

# Start the API server in the background
echo "Starting API server..."
python run_api.py > logs/api.log 2>&1 &
API_PID=$!
echo "API server started with PID $API_PID"

# Wait a moment for the API to start
sleep 5

# Start the frontend in the background
echo "Starting frontend..."
python -m streamlit run src/frontend.py --server.port 8501 --server.headless true > logs/frontend.log 2>&1 &
FRONTEND_PID=$!
echo "Frontend started with PID $FRONTEND_PID"

# Save PIDs for potential cleanup
echo "$API_PID" > api.pid
echo "$FRONTEND_PID" > frontend.pid

echo "Supply Chain Disruption Predictor is running!"
echo "API: http://localhost:8000"
echo "Frontend: http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop"

# Wait for both processes (this won't work in a simple script, so we'll just show status)
echo "Processes started. To stop, run: kill \$(cat api.pid) \$(cat frontend.pid)"

# Tail the logs to show output
tail -f logs/api.log &
TAIL_PID=$!
sleep 2
tail -f logs/frontend.log &
TAIL_PID2=$!

# Wait indefinitely
while true; do
  sleep 60
done