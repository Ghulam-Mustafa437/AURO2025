# 🧪 Testing Guide - AURO2025 Project

## ✅ WINDOWS VALIDATION (Just Completed!)

**Status:** ✅ **PROJECT STRUCTURE IS VALID**

Your project has been verified and all files are in place:
- ✅ All 7 critical files present
- ✅ All 6 ROS2 packages configured
- ✅ 3 scenarios properly defined
- ✅ All 17 required parameters in each scenario
- ✅ Robot count within limits (1-3)

**What this means:** The project is correctly configured and ready for development!

---

## 🚀 FULL TESTING (Requires Dev Container)

### Why You Need Dev Container?

This is a **ROS2 robotics project** that requires:
- ROS2 Humble (Linux only)
- Gazebo simulator (3D physics)
- TurtleBot3 packages
- Navigation stack (Nav2)

❌ **Cannot run on Windows natively**
✅ **Must use Docker Dev Container**

---

## 📋 STEP-BY-STEP: How to Test Your Project

### **Step 1: Install Prerequisites**

#### A. Install Docker Desktop
1. Download from: https://www.docker.com/products/docker-desktop
2. Install and restart your computer
3. Start Docker Desktop
4. Verify it's running (Docker icon in system tray)

#### B. Install VS Code Extensions
1. Open VS Code
2. Install extension: **Dev Containers** (`ms-vscode-remote.remote-containers`)
3. Install extension: **Docker** (`ms-azuretools.vscode-docker`) [optional]

### **Step 2: Open Project in Dev Container**

1. **Open VS Code**
2. **File → Open Folder** → Select: `f:\Personal\Sunjhu Projects\AURO2025`
3. VS Code will detect `.devcontainer/devcontainer.json`
4. Click notification: **"Reopen in Container"**
   - Or: Press `F1` → Type "Reopen in Container" → Select it
5. **Wait 5-10 minutes** for first-time setup:
   - Docker pulls ROS2 image (~2-3 GB)
   - Installs dependencies
   - Configures environment

**You'll know it's ready when:**
- Terminal prompt shows: `ubuntu@...:/workspaces/AURO2025$`
- Bottom left shows: "Dev Container: auro-vnc"

### **Step 3: Build the Workspace**

In the Dev Container terminal:

```bash
# Navigate to workspace
cd /workspaces/AURO2025

# Build all packages
colcon build --symlink-install

# This will take 2-5 minutes
# You should see: "Summary: X packages finished"
```

**Expected output:**
```
Starting >>> assessment_interfaces
Starting >>> auro_interfaces
...
Finished <<< solution [1.23s]
Summary: 6 packages finished
```

**If build fails:** Check error messages, usually missing dependencies.

### **Step 4: Source the Workspace**

```bash
# Load ROS2 environment
source /opt/ros/humble/setup.bash

# Load your workspace
source install/setup.bash
```

**Tip:** Add to `~/.bashrc` to auto-source:
```bash
echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc
echo "source /workspaces/AURO2025/install/setup.bash" >> ~/.bashrc
```

---

## 🧪 TESTING OPTIONS

### **Option 1: Quick Validation (Recommended First)**

```bash
# Check submission compliance
./rcutil.py check-submission
```

**What it checks:**
- ✅ All required parameters in launch file
- ✅ Scenarios properly configured
- ✅ No unauthorized package modifications
- ✅ Launch file is valid

**Expected output:**
```
✅ Assessment packages have not been locally changed
✅ All required parameters present
✅ Scenarios valid
```

### **Option 2: List Scenarios**

```bash
./rcutil.py list-scenarios
```

**Expected output:**
```
Scenarios defined in devcontainer.json:

1. Scenario 1 - Single Robot Test
   Description: Basic test with one robot...
   Robots: 1
   
2. Scenario 2 - Two Robots No Noise
   Description: Two robots working together...
   Robots: 2
   
3. Scenario 3 - Three Robots With Sensor Noise
   Description: Maximum three robots...
   Robots: 3
```

### **Option 3: Test Launch File**

```bash
# Show all available parameters
ros2 launch solution solution_launch.py --show-args
```

**Expected output:** List of 17+ parameters with descriptions

### **Option 4: Run Basic Simulation**

```bash
# Test with single robot and visualization
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_rviz:=true \
    headless:=false \
    experiment_duration:=60
```

**What should happen:**
1. Gazebo window opens with 3D simulation
2. Arena appears with barrels and zones
3. One TurtleBot3 robot spawns
4. RViz window shows robot sensors
5. Terminal shows: "robot1 - Ready to go"

**To stop:** Press `Ctrl+C` in terminal

### **Option 5: Run Headless (Fast Testing)**

```bash
# Run without GUI for faster testing
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_rviz:=false \
    headless:=true \
    experiment_duration:=30
```

**Advantages:**
- No GUI = faster
- Can run multiple tests quickly
- Good for algorithm testing

### **Option 6: Run Predefined Scenarios**

```bash
# Run scenario 1
./rcutil.py run-scenario "Scenario 1 - Single Robot Test"

# Run scenario 2
./rcutil.py run-scenario "Scenario 2 - Two Robots No Noise"

# Run scenario 3
./rcutil.py run-scenario "Scenario 3 - Three Robots With Sensor Noise"
```

---

## 🔍 WHAT TO LOOK FOR (Is it Working?)

### ✅ **Signs Everything is Working:**

1. **Gazebo Opens** (if not headless)
   - 3D world loads
   - Barrels appear (red and blue)
   - Zones appear (green and cyan/blue)
   - Robot(s) spawn

2. **Terminal Output Shows:**
   ```
   [INFO] [barrel_manager]: Barrel manager started
   [INFO] [visual_sensor]: Visual sensor ready
   [INFO] [robot_controller-1]: robot1 - Initial pose: x=0.0, y=0.0, yaw=0.0
   [INFO] [robot_controller-1]: robot1 - Ready to go
   ```

3. **RViz Shows** (if enabled)
   - Robot model
   - LiDAR scan (red dots)
   - Camera view
   - Map (if using Nav2)

4. **ROS Topics Active:**
   ```bash
   # Check topics are publishing
   ros2 topic list
   
   # Should see:
   # /robot1/barrels
   # /robot1/zones
   # /robot1/scan
   # /robot1/odom
   # /barrel_log
   # etc.
   ```

5. **Services Available:**
   ```bash
   ros2 service list
   
   # Should see:
   # /pick_up_item
   # /offload_item
   # /decontaminate
   ```

### ❌ **Signs of Problems:**

1. **Build Errors**
   - Missing dependencies
   - Fix: `rosdep install -i --from-path src --rosdistro humble -y`

2. **Launch Fails**
   - "Package not found" → Didn't source workspace
   - Fix: `source install/setup.bash`

3. **Gazebo Doesn't Start**
   - Display issue in VNC
   - Fix: Access VNC at http://localhost:6080

4. **Robot Doesn't Move**
   - Normal! `robot_controller.py` is just a template
   - You need to implement the control logic

---

## 📊 TESTING YOUR IMPLEMENTATION

Once you implement `robot_controller.py`, test these behaviors:

### **Test 1: Barrel Detection**
```bash
# Run with debug visualization
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    vision_sensor_debug:=true \
    use_rviz:=true
```

**Check:** 
- Terminal shows detected barrels
- Debug image shows bounding boxes
- `/robot1/barrels` topic publishes data

### **Test 2: Navigation**
```bash
# Test with Nav2
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_nav2:=true \
    use_rviz:=true
```

**Check:**
- Robot can set navigation goals
- Path planning works
- Robot avoids obstacles

### **Test 3: Barrel Pickup**
```bash
# Monitor services
ros2 topic echo /barrel_holders
```

**Check:**
- Call `/pick_up_item` service
- Barrel attaches to robot
- `/barrel_holders` shows attachment

### **Test 4: Multi-Robot**
```bash
ros2 launch solution solution_launch.py \
    num_robots:=2 \
    use_rviz:=true
```

**Check:**
- Two robots spawn
- Both have separate namespaces
- No collisions between robots

### **Test 5: Performance**
```bash
# Run full scenario
./rcutil.py run-scenario "Scenario 3 - Three Robots With Sensor Noise"

# Check data log
cat data_log_*.csv
```

**Check:**
- Barrels collected count increases
- Contamination levels managed
- CSV file has data

---

## 🐛 TROUBLESHOOTING

### **"Cannot connect to Docker daemon"**
- Start Docker Desktop
- Wait for it to fully start
- Restart VS Code

### **"Package 'solution' not found"**
```bash
colcon build --symlink-install
source install/setup.bash
```

### **"Display not available"**
- For auro-vnc: Open browser to http://localhost:6080
- Or use headless mode: `headless:=true use_rviz:=false`

### **Gazebo crashes/freezes**
- Reduce load: `visualise_sensors:=false`
- Allocate more memory to Docker
- Close other applications

### **Robot doesn't move**
- Expected! Template has no navigation logic
- Implement in `robot_controller.py`

---

## 📈 PERFORMANCE BENCHMARKS

**Successful test should show:**

| Metric | Expected |
|--------|----------|
| Build time | 2-5 minutes (first time) |
| Launch time | 10-30 seconds |
| Robot spawn | < 5 seconds after launch |
| Barrel detection | Immediate when in view |
| Service response | < 100ms |
| Navigation | Smooth movement |

---

## 📝 TESTING CHECKLIST

Before submission, verify:

- [ ] `colcon build` completes without errors
- [ ] `./rcutil.py check-submission` passes
- [ ] All 3 scenarios run without crashes
- [ ] Robots detect barrels correctly
- [ ] Pick up service works
- [ ] Offload service works
- [ ] Decontamination service works
- [ ] Data logger creates CSV files
- [ ] Multi-robot coordination works (if using >1)
- [ ] Works with sensor noise enabled
- [ ] Works with encoder odometry

---

## 🎯 QUICK REFERENCE

**Most Common Commands:**
```bash
# Build
colcon build --symlink-install && source install/setup.bash

# Quick test
ros2 launch solution solution_launch.py num_robots:=1

# Validate
./rcutil.py check-submission

# Run scenario
./rcutil.py run-scenario "Scenario 1 - Single Robot Test"

# Check topics
ros2 topic list
ros2 topic echo /robot1/barrels

# Check services
ros2 service list
ros2 service call /pick_up_item auro_interfaces/srv/ItemRequest "{robot_id: 'robot1'}"
```

---

## ✅ YOU'RE READY IF...

- ✅ Project structure validated (you already did this!)
- ✅ Docker Desktop installed and running
- ✅ VS Code with Dev Containers extension
- ✅ Can open project in container
- ✅ `colcon build` succeeds
- ✅ `./rcutil.py check-submission` passes
- ✅ Simulation launches without errors

**Then you can start implementing `robot_controller.py`!**

---

## 📚 Next Steps

1. **Today:** Run `check_project.py` on Windows ✅ (Already done!)
2. **Setup:** Install Docker + VS Code extensions
3. **First Time:** Open in Dev Container, build workspace
4. **Test:** Run basic simulation
5. **Develop:** Implement `robot_controller.py`
6. **Validate:** Run all scenarios
7. **Submit:** Create ZIP with `./rcutil.py zip-workspace`

---

**Need Help?** Check:
- `solution/README.md` - Implementation guide
- `ASSESSMENT_COMPLIANCE.md` - Requirements
- `PROJECT_OVERVIEW.md` - System architecture
