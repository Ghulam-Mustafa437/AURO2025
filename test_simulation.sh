#!/bin/bash
# Quick simulation test script

echo "=========================================="
echo "Starting AURO2025 Simulation Test"
echo "=========================================="
echo ""
echo "Go to http://localhost:6080 in your browser"
echo "You should see Gazebo and RViz windows"
echo ""
echo "Press Ctrl+C to stop the simulation"
echo ""

cd /workspaces/AURO2025
source install/setup.bash

ros2 launch solution solution_launch.py \
  num_robots:=1 \
  use_rviz:=true \
  headless:=false \
  experiment_duration:=600 \
  sensor_noise:=false \
  wait_for_barrels:=true
