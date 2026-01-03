#!/bin/bash
# Start AURO2025 test with working robot controller

echo "=========================================="
echo "Starting AURO2025 Autonomous Robot Test"
echo "=========================================="
echo ""
echo "✅ Robot controller implemented with:"
echo "   - Barrel detection and collection"
echo "   - Zone navigation and offloading"
echo "   - Contamination monitoring"
echo "   - Simple proportional control"
echo ""
echo "🌐 View in browser: http://localhost:6080"
echo ""
echo "Press Ctrl+C to stop"
echo "=========================================="
echo ""

cd /workspaces/AURO2025
source install/setup.bash

export DISPLAY=:1

ros2 launch solution solution_launch.py \
  num_robots:=1 \
  use_rviz:=true \
  headless:=false \
  experiment_duration:=600 \
  sensor_noise:=false \
  wait_for_barrels:=true \
  use_nav2:=false
