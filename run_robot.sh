#!/bin/bash
echo "=========================================="
echo "  AURO2025 Robot - Fresh Start"
echo "=========================================="

# Clean everything
echo "Cleaning up old processes..."
killall -9 gzserver gzclient rviz2 python3 2>/dev/null
sleep 2

# Go to workspace
cd /workspaces/AURO2025
source install/setup.bash

# Set display
export DISPLAY=:1

echo ""
echo "Starting simulation..."
echo "View at: http://localhost:6080"
echo ""

# Launch
ros2 launch solution solution_launch.py \
  num_robots:=1 \
  use_rviz:=true \
  headless:=false \
  experiment_duration:=600 \
  sensor_noise:=false \
  wait_for_barrels:=true \
  use_nav2:=false
