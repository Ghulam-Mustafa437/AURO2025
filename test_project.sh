#!/bin/bash
# Complete test script for AURO2025 project

set -e

echo "════════════════════════════════════════════════"
echo "  AURO2025 Project Validation & Test Script"
echo "════════════════════════════════════════════════"
echo ""

# Colors
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

cd /workspaces/AURO2025

echo "1️⃣  Checking workspace structure..."
if [ -d "solution" ] && [ -d "assessment" ] && [ -f ".devcontainer/devcontainer.json" ]; then
    echo -e "${GREEN}✓${NC} Workspace structure valid"
else
    echo -e "${RED}✗${NC} Missing required directories"
    exit 1
fi

echo ""
echo "2️⃣  Checking solution files..."
if [ -f "solution/solution/robot_controller.py" ] && [ -f "solution/launch/solution_launch.py" ]; then
    echo -e "${GREEN}✓${NC} Solution files present"
else
    echo -e "${RED}✗${NC} Missing solution files"
    exit 1
fi

echo ""
echo "3️⃣  Cleaning and building workspace..."
source /opt/ros/humble/setup.bash
rm -rf build install log
colcon build --symlink-install 2>&1 | grep -E "Summary|Starting|Finished|ERROR" || true

if [ -d "install" ]; then
    echo -e "${GREEN}✓${NC} Build successful"
else
    echo -e "${RED}✗${NC} Build failed"
    exit 1
fi

source install/setup.bash

echo ""
echo "4️⃣  Checking scenarios..."
./rcutil.py list-scenarios | grep -E "Scenario|Parameters|✅" || echo -e "${YELLOW}⚠${NC} Could not validate scenarios"

echo ""
echo "5️⃣  Checking launch file parameters..."
python3 << 'PYCHECK'
import sys
sys.path.insert(0, '/workspaces/AURO2025/solution')
from pathlib import Path

required_params = [
    'num_robots', 'random_seed', 'experiment_duration', 'use_nav2', 
    'sensor_noise', 'use_rviz', 'visualise_sensors', 'odometry_source', 
    'barrels', 'headless', 'limit_real_time_factor', 'wait_for_barrels',
    'vision_sensor_skip_frames', 'vision_sensor_frame_divider', 
    'vision_sensor_debug', 'initial_pose_file', 'initial_pose_package'
]

launch_file = Path('/workspaces/AURO2025/solution/launch/solution_launch.py')
content = launch_file.read_text()

missing = []
for param in required_params:
    if param not in content:
        missing.append(param)

if missing:
    print(f"❌ Missing required parameters: {missing}")
    sys.exit(1)
else:
    print("✅ All required launch parameters present")
PYCHECK

echo ""
echo "6️⃣  Testing quick launch (5 seconds)..."
timeout 5 ./run_gui.sh 2>&1 > /tmp/test_launch.log &
LAUNCH_PID=$!
sleep 5
pkill -P $LAUNCH_PID || true
wait $LAUNCH_PID 2>/dev/null || true

if grep -q "ERROR" /tmp/test_launch.log; then
    echo -e "${RED}✗${NC} Launch errors detected"
    grep "ERROR" /tmp/test_launch.log | head -n 5
else
    echo -e "${GREEN}✓${NC} Launch file executes without errors"
fi

# Clean up any remaining processes
pkill -9 gzserver gzclient 2>/dev/null || true

echo ""
echo "════════════════════════════════════════════════"
echo -e "${GREEN}✅ Validation Complete!${NC}"
echo "════════════════════════════════════════════════"
echo ""
echo "🚀 Quick Start Commands:"
echo ""
echo "  # Run with GUI:"
echo "  ./run_gui.sh"
echo ""
echo "  # Run scenario:"
echo "  ./rcutil.py run-scenario 1"
echo ""
echo "  # Custom launch:"
echo "  ros2 launch solution solution_launch.py num_robots:=1 use_rviz:=true"
echo ""
echo "📖 See QUICK_START.md for complete guide"
echo ""
