#!/bin/bash
# Script to run AURO2025 solution with GUI (Gazebo + RViz)
# For use with VNC desktop (auro-vnc devcontainer)

set -e

echo "=== AURO2025 GUI Launcher ==="
echo "Stopping any existing Gazebo/RViz processes..."
pkill -9 gzclient || true
pkill -9 gzserver || true
pkill -9 rviz2 || true
sleep 2

echo "Setting up environment..."
cd /workspaces/AURO2025

# Source ROS and workspace
source /opt/ros/humble/setup.bash
source install/setup.bash

# Configure display for VNC
export DISPLAY=${DISPLAY:-:1}
export QT_X11_NO_MITSHM=1
export LIBGL_ALWAYS_SOFTWARE=1
export LIBGL_DRI3_DISABLE=1

echo "Display: $DISPLAY"
echo "Launching solution with GUI..."
echo ""
echo "View the simulation at: http://localhost:6080"
echo "Press Ctrl+C to stop"
echo ""

# Launch with GUI enabled (no Nav2 since map not available)
exec ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_rviz:=true \
    headless:=false \
    use_nav2:=false \
    sensor_noise:=false \
    experiment_duration:=600 \
    random_seed:=42
