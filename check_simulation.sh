#!/bin/bash
# Check if simulation is running

echo "=========================================="
echo "AURO2025 Simulation Status Check"
echo "=========================================="
echo ""

# Check Gazebo
if pgrep -f gzserver > /dev/null; then
    echo "✅ Gazebo Server: RUNNING"
else
    echo "❌ Gazebo Server: NOT RUNNING"
fi

if pgrep -f gzclient > /dev/null; then
    echo "✅ Gazebo Client (GUI): RUNNING"
else
    echo "❌ Gazebo Client (GUI): NOT RUNNING"
fi

# Check RViz
if pgrep -f rviz2 > /dev/null; then
    echo "✅ RViz: RUNNING"
else
    echo "❌ RViz: NOT RUNNING"
fi

# Check robot controller
if pgrep -f robot_controller > /dev/null; then
    echo "✅ Robot Controller: RUNNING"
else
    echo "❌ Robot Controller: NOT RUNNING"
fi

# Check windows
echo ""
echo "Checking GUI windows on display :1..."
DISPLAY=:1 xwininfo -root -tree | grep -E "(Gazebo|RViz)" > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ GUI Windows: VISIBLE on display :1"
    echo ""
    echo "Window details:"
    DISPLAY=:1 xwininfo -root -tree | grep -E "(Gazebo|RViz)"
else
    echo "❌ GUI Windows: NOT FOUND"
fi

echo ""
echo "=========================================="
echo "To view: Open http://localhost:6080 in browser"
echo "To stop: pkill -f 'gazebo|rviz'"
echo "=========================================="
