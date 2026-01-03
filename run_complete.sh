#!/bin/bash

# Complete run script for AURO2025

echo "🧹 Cleaning up old processes..."
killall -9 gzserver gzclient rviz2 python3 ros2 2>/dev/null
sleep 3

echo "🚀 Starting simulation..."
cd /workspaces/AURO2025
source install/setup.bash
export DISPLAY=:1

# Start assessment in background
ros2 launch assessment assessment.launch.py gui:=true &
LAUNCH_PID=$!

echo "⏳ Waiting 45 seconds for Gazebo to start..."
sleep 45

echo "🤖 Starting robot controller..."
ros2 run solution robot_controller &
ROBOT_PID=$!

echo ""
echo "✅ System running!"
echo "   - Assessment PID: $LAUNCH_PID"
echo "   - Robot PID: $ROBOT_PID"
echo ""
echo "📺 View at: http://localhost:6080"
echo ""
echo "Press Ctrl+C to stop"

# Wait for interrupt
wait
