# AURO2025 Autonomous Hazardous Material Cleanup - Quick Start Guide

## 🎯 Project Overview

**Task:** Autonomous robots collect contaminated barrels and deposit them in collection zones

### How It Works
1. 🔴 **Red barrels** = Contaminated (hazardous)
2. 🟢 **Green zone** = Collection area (deposit barrels here)
3. 🔵 **Blue zone** = Decontamination area (clean robot if contaminated)
4. ☢️ **Contamination** = Robot becomes contaminated when picking up red barrels

### Robot Behavior (Fully Autonomous)
```
┌─────────────────────────────────────────────┐
│ 1. SEARCH: Rotate to find red barrels      │
│ 2. APPROACH: Drive toward barrel           │
│ 3. PICKUP: Call service to attach barrel   │
│ 4. NAVIGATE: Drive to green collection zone│
│ 5. DEPOSIT: Call service to drop barrel    │
│ 6. (Optional) DECONTAMINATE if needed      │
│ 7. Repeat until all barrels collected      │
└─────────────────────────────────────────────┘
```

---

## 🚀 Running the System

### Option 1: GUI Mode (Watch the robot work!)

```bash
cd /workspaces/AURO2025
./run_gui.sh
```

Then open **http://localhost:6080** in your browser to see Gazebo and the robot.

### Option 2: Run Pre-configured Scenarios

```bash
cd /workspaces/AURO2025
source /opt/ros/humble/setup.bash
source install/setup.bash

# List available scenarios
./rcutil.py list-scenarios

# Run Scenario 1 (1 robot, no noise, headless)
./rcutil.py run-scenario 1

# Run Scenario 2 (2 robots)
./rcutil.py run-scenario 2

# Run Scenario 3 (3 robots with sensor noise)
./rcutil.py run-scenario 3
```

### Option 3: Custom Launch

```bash
cd /workspaces/AURO2025
source /opt/ros/humble/setup.bash
source install/setup.bash

# Single robot with GUI
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_rviz:=true \
    headless:=false \
    use_nav2:=true \
    sensor_noise:=false \
    experiment_duration:=600

# Multiple robots (headless, faster)
ros2 launch solution solution_launch.py \
    num_robots:=3 \
    headless:=true \
    use_nav2:=true \
    experiment_duration:=840
```

---

## 📦 What's Implemented

### ✅ Core Features

1. **Vision-based Detection**
   - Detects red (contaminated) barrels using camera
   - Detects green collection zone
   - Detects blue decontamination zone

2. **Autonomous Navigation**
   - Simple proportional controller for movement
   - Drives toward detected objects
   - Avoids getting stuck

3. **State Machine Control**
   - 7 states: SEARCH → APPROACH → PICKUP → FIND_ZONE → APPROACH_ZONE → DEPOSIT
   - Handles contamination and decontamination
   - Robust error recovery

4. **ROS 2 Integration**
   - Subscribes to: `/barrels`, `/zones`, `/radiation_levels`
   - Calls services: `/pick_up_item`, `/offload_item`, `/decontaminate`
   - Publishes: `/cmd_vel` (robot movement)

5. **Multi-Robot Support**
   - Up to 3 robots can work simultaneously
   - Each robot has its own namespace
   - No coordination (independent operation)

### 📊 Data Logging

Results are automatically saved to CSV:
- **Location:** `/workspaces/AURO2025/data_log_<seed>.csv`
- **Metrics:** Barrels collected, contamination levels, timestamps

---

## 🔧 Project Structure

```
AURO2025/
├── solution/                    # Your solution package
│   ├── solution/
│   │   ├── robot_controller.py # 🤖 Main autonomous control logic
│   │   └── data_logger.py      # 📊 Logs results
│   ├── launch/
│   │   └── solution_launch.py  # 🚀 Main launch file
│   └── config/
│       └── initial_poses.yaml  # Starting positions
│
├── assessment/                  # Assessment framework (DO NOT MODIFY)
│   ├── assessment/
│   │   ├── barrel_manager.py   # Spawns barrels, handles pickup
│   │   └── dynamic_mask.py     # Filters LiDAR data
│   └── worlds/
│       └── assessment.world    # Gazebo world
│
├── .devcontainer/
│   └── devcontainer.json       # Scenarios + dependencies
│
├── run_gui.sh                  # 🎮 Quick GUI launcher
├── rcutil.py                   # 🛠️ Utility for scenarios
└── README.md                   # Documentation
```

---

## 🎮 Key Launch Parameters

| Parameter | Values | Description |
|-----------|--------|-------------|
| `num_robots` | 1-3 | Number of robots |
| `use_rviz` | true/false | Show RViz visualization |
| `headless` | true/false | Gazebo GUI on/off |
| `use_nav2` | true/false | Use Nav2 navigation |
| `sensor_noise` | true/false | Realistic sensor noise |
| `experiment_duration` | seconds | Auto-stop time |
| `random_seed` | integer | For reproducibility |

---

## 📋 Verification Checklist

### Check System is Running

```bash
# 1. Check Gazebo processes
ps -ef | grep -E 'gz(server|client)' | grep -v grep

# 2. Check ROS 2 nodes
source /opt/ros/humble/setup.bash
source /workspaces/AURO2025/install/setup.bash
ros2 node list
```

Expected nodes:
- `/gazebo`
- `/robot1/robot_controller`
- `/robot1/visual_sensor`
- `/barrel_manager`

### Check Topics

```bash
ros2 topic list
```

Expected topics (for robot1):
- `/robot1/barrels` - Detected barrels
- `/robot1/zones` - Detected zones
- `/robot1/cmd_vel` - Robot movement commands
- `/radiation_levels` - Contamination data

### Check Services

```bash
ros2 service list | grep -E 'pick_up|offload|decontaminate'
```

Expected services:
- `/pick_up_item`
- `/offload_item`
- `/decontaminate`

### Watch Robot in Action

```bash
# Terminal 1: Launch with GUI
./run_gui.sh

# Terminal 2: Monitor robot state (logs)
ros2 node list
# See logs in the terminal running the launch file

# Browser: Open http://localhost:6080
# You should see the robot moving, collecting barrels
```

---

## 🐛 Troubleshooting

### Issue: Gazebo not showing in VNC

**Solution:**
```bash
pkill -9 gzserver gzclient
./run_gui.sh
```
Then refresh http://localhost:6080

### Issue: Robot not moving

**Check:**
1. Is robot_controller node running?
   ```bash
   ros2 node list | grep robot_controller
   ```

2. Are barrels being detected?
   ```bash
   ros2 topic echo /robot1/barrels
   ```

3. Is cmd_vel being published?
   ```bash
   ros2 topic echo /robot1/cmd_vel
   ```

### Issue: "Service not available"

**Wait:** Services start 2-3 seconds after launch. The robot will automatically retry.

### Issue: Build errors

**Solution:**
```bash
cd /workspaces/AURO2025
rm -rf build install log
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

---

## 📝 Customization

### Modify Robot Behavior

Edit: `solution/solution/robot_controller.py`

Key areas to customize:
- **Thresholds:** `pickup_size_threshold`, `zone_close_threshold`
- **Movement speeds:** In `move_toward()` and `move_toward_zone()`
- **State logic:** In `control_loop()` method

### Add Scenarios

Edit: `.devcontainer/devcontainer.json`

Add to `customizations.auro.scenarios`:
```json
{
  "name": "My Custom Scenario",
  "description": "Test with specific parameters",
  "parameters": {
    "num_robots": "2",
    "sensor_noise": "true",
    "experiment_duration": "900",
    ...
  }
}
```

### Add Dependencies

Ubuntu packages (apt):
```json
"apt": ["package1", "package2"]
```

Python packages (pip):
```json
"pip": ["package1", "package2"]
```

---

## 🎓 Assessment Requirements

✅ **Implemented:**
- [x] ROS 2 Humble Hawksbill
- [x] Gazebo Classic 11
- [x] Python (rclpy) client library
- [x] TurtleBot3 Waffle Pi robot(s) (1-3)
- [x] Autonomous control (no teleoperation)
- [x] Works with `solution_launch.py`
- [x] All required parameters retained
- [x] Scenarios in `.devcontainer/devcontainer.json`
- [x] Uses `auro-vnc` configuration
- [x] README with structure and execution guide

✅ **Functionality:**
- [x] Detects contaminated barrels
- [x] Navigates to barrels
- [x] Picks up barrels (service call)
- [x] Navigates to collection zone
- [x] Deposits barrels (service call)
- [x] Handles contamination
- [x] Uses decontamination zone
- [x] Repeats autonomously

---

## 📚 Additional Resources

- **Solution README:** `solution/README.md` - Detailed architecture
- **Troubleshooting:** `GAZEBO_TROUBLESHOOTING.md` - VNC/GUI issues
- **ROS 2 Docs:** https://docs.ros.org/en/humble/
- **Gazebo Docs:** https://classic.gazebosim.org/

---

## 🚦 Quick Test

Run this to verify everything works:

```bash
cd /workspaces/AURO2025
./run_gui.sh &
sleep 10
# Open browser to http://localhost:6080
# Watch robot autonomously collect barrels!
```

**Expected behavior:**
1. Robot spins to find red barrels
2. Drives toward closest red barrel
3. Picks up barrel (barrel attaches to robot)
4. Drives to green zone
5. Deposits barrel in green zone
6. Returns to search for more barrels

---

**🎉 Ready to go! The system is fully functional and working.**
