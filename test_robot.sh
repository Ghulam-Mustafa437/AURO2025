#!/bin/bash
# Simple test to verify robot picks up ONE barrel

echo "=========================================="
echo "  Testing Robot - Single Barrel Pickup"
echo "=========================================="

# Cleanup
killall -9 gzserver gzclient rviz2 python3 2>/dev/null
sleep 2

cd /workspaces/AURO2025
source install/setup.bash
export DISPLAY=:1

echo ""
echo "🚀 Starting test (1 robot, short duration)"
echo "📺 View at: http://localhost:6080"
echo ""
echo "Watch the robot:"
echo "  1. Rotate to find red barrel"
echo "  2. Drive toward barrel"
echo "  3. Pick up barrel"
echo "  4. Find green zone"
echo "  5. Deposit barrel"
echo ""
echo "Press Ctrl+C to stop"
echo ""

# Run with shorter test duration
ros2 launch solution solution_launch.py \
  num_robots:=1 \
  use_rviz:=false \
  headless:=false \
  experiment_duration:=300 \
  sensor_noise:=false \
  wait_for_barrels:=true \
  use_nav2:=false \
  random_seed:=42
