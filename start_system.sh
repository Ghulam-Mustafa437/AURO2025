#!/bin/bash
set -e

echo "🧹 Cleaning up..."
killall -9 gzserver gzclient rviz2 2>/dev/null || true
sleep 2

echo "🚀 Starting complete AURO2025 system..."
cd /workspaces/AURO2025
source install/setup.bash
export DISPLAY=:1

# Start assessment
ros2 launch assessment assessment.launch.py gui:=true &
ASSESSMENT_PID=$!
echo "   Assessment PID: $ASSESSMENT_PID"

echo "⏳ Waiting 50 seconds for environment to load..."
sleep 50

echo "🤖 Starting robot controller..."
ros2 run solution robot_controller --ros-args -r __ns:=/robot1 &
ROBOT_PID=$!
echo "   Robot PID: $ROBOT_PID"

echo ""
echo "✅ SYSTEM RUNNING!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📺 View at: http://localhost:6080"
echo ""
echo "The robot will:"
echo "  1. Search for RED barrels (contaminated)"
echo "  2. Move toward closest red barrel"
echo "  3. Pick it up when close enough"
echo "  4. Navigate to GREEN zone"
echo "  5. Deposit barrel"
echo "  6. Check if contaminated (radiation)"
echo "  7. If contaminated: go to CYAN zone first"
echo "  8. Repeat for all barrels"
echo ""
echo "Press Ctrl+C to stop"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

wait
