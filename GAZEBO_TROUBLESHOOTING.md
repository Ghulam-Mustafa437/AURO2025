# Gazebo/VNC Display Troubleshooting Guide

## Current Status
✅ **X Server (VNC)**: Running on display :1  
✅ **Gazebo Server**: Running (PID visible in `ps -ef`)  
✅ **Gazebo Client**: Running (PID visible in `ps -ef`)  
✅ **ROS2 Nodes**: `/gazebo` and `/gazebo_ros_state` active  

⚠️ **Issue**: Gazebo window may not be visible on VNC desktop at http://localhost:6080

## Root Cause
The issue is likely related to:
1. **OpenGL rendering** in containerized environment
2. **Window manager** (Fluxbox) may need window focus
3. **Software rendering** vs hardware acceleration

## Solution: Access GUI

### Option 1: Use run_gui.sh (Recommended)
```bash
cd /workspaces/AURO2025
./run_gui.sh
```

Then open http://localhost:6080 in your browser. You should see the Gazebo window.

### Option 2: Direct Launch
```bash
cd /workspaces/AURO2025
source /opt/ros/humble/setup.bash
source install/setup.bash

# Set GUI environment variables
export DISPLAY=:1
export QT_X11_NO_MITSHM=1
export LIBGL_ALWAYS_SOFTWARE=1
export LIBGL_DRI3_DISABLE=1

# Launch with GUI
ros2 launch solution solution_launch.py \
    use_rviz:=true \
    headless:=false \
    num_robots:=1 \
    use_nav2:=true
```

### Option 3: Use Scenarios (Headless - No GUI)
```bash
cd /workspaces/AURO2025
source /opt/ros/humble/setup.bash
source install/setup.bash

# List scenarios
./rcutil.py list-scenarios

# Run scenario (headless by default)
./rcutil.py run-scenario 1
```

## Verify System is Running

### Check Processes
```bash
ps -ef | grep -E 'gz(server|client)|rviz' | grep -v grep
```

### Check ROS2 Nodes
```bash
source /opt/ros/humble/setup.bash
source /workspaces/AURO2025/install/setup.bash
ros2 node list
```

Expected output:
- `/gazebo`
- `/gazebo_ros_state`
- `/robot1/...` (various robot nodes)

### Check Topics
```bash
ros2 topic list
```

## VNC Desktop Tips

1. **Connect to VNC**: Open http://localhost:6080 in your browser
2. **Right-click menu**: Right-click on the desktop to open Fluxbox menu
3. **Refresh**: If the screen is white, click "Connect" in the noVNC toolbar
4. **Window focus**: Sometimes windows open behind others - try Alt+Tab

## Common Issues

### Issue: White screen in VNC
**Solution**: 
- Gazebo may be starting - wait 10-30 seconds
- Right-click desktop to verify Fluxbox is responsive
- Check if processes are running with `ps -ef | grep gzclient`

### Issue: "Gazebo already running" error
**Solution**:
```bash
pkill -9 gzserver gzclient
sleep 2
# Then relaunch
```

### Issue: No robot spawns
**Check**: 
- Look at terminal output for errors
- Verify `/robot1/...` nodes exist: `ros2 node list`
- Check logs: `tail -f ~/.ros/log/latest/launch.log`

## Project Structure

This project uses:
- **ROS 2 Humble** with Gazebo Classic 11
- **TurtleBot3 Waffle Pi** robots (up to 3)
- **Autonomous navigation** with Nav2 (optional)
- **Hazardous material cleanup task**

## Launch File Parameters

Key parameters for `solution_launch.py`:
- `num_robots`: 1-3 robots
- `use_nav2`: true/false (use Nav2 navigation stack)
- `use_rviz`: true/false (launch RViz)
- `headless`: true/false (Gazebo GUI on/off)
- `sensor_noise`: true/false (realistic sensor noise)
- `experiment_duration`: seconds (simulation runtime)
- `random_seed`: integer (reproducibility)

## Next Steps

1. ✅ System is running (Gazebo + ROS2 nodes active)
2. 🔄 Access GUI at http://localhost:6080
3. 📝 Implement robot controller in `solution/solution/robot_controller.py`
4. 🧪 Test with different scenarios using `./rcutil.py`
