# Solution Package - AURO2025 Assessment

## Overview
This package contains the solution implementation for the AURO2025 autonomous hazardous material collection assessment task. The system controls TurtleBot3 Waffle Pi robot(s) to autonomously collect contaminated barrels and deposit them in designated collection zones.

## Workspace Structure

```
solution/
├── config/
│   ├── custom_rviz_windows.yaml          # RViz window configurations
│   └── initial_poses.yaml                # Robot starting positions (1-5 robots)
├── launch/
│   └── solution_launch.py                # Main launch file (DO NOT REMOVE EXISTING PARAMETERS)
├── params/
│   └── custom_nav2_params_namespaced.yaml # Nav2 navigation parameters
├── solution/
│   ├── __init__.py
│   ├── robot_controller.py               # Main robot control logic
│   └── data_logger.py                    # Experiment data logging
├── test/                                 # Unit tests
├── package.xml                           # ROS2 package manifest
├── setup.py                              # Python package setup
└── README.md                             # This file
```

## System Architecture

### Main Components

#### 1. robot_controller.py
**Purpose:** Main autonomous control logic for each robot

**Implementation:**
- State machine-based control system with 7 states:
  - IDLE: Robot stopped
  - SEARCHING_BARREL: Looking for contaminated barrels
  - NAVIGATING_TO_BARREL: Moving towards detected barrel
  - PICKING_UP: Executing pickup service call
  - NAVIGATING_TO_ZONE: Moving to collection zone with barrel
  - OFFLOADING: Depositing barrel in zone
  - DECONTAMINATING: Moving to and using decontamination zone

**Subscriptions:**
- `barrels` (BarrelList) - Detects contaminated items via vision sensor
- `zones` (ZoneList) - Detects collection (green) and decontamination (cyan) zones
- `odom` (Odometry) - Robot position and orientation
- `/radiation_levels` (Radiation) - Monitors contamination level

**Services Used:**
- `/pick_up_item` - Attaches barrel to robot
- `/offload_item` - Detaches and deposits barrel

**Navigation:**
- Simple proportional controller for movement
- Calculates distance and angle to targets
- Adjusts linear and angular velocity based on error
- Can be extended to use Nav2 for advanced path planning

**Behavior:**
1. Search for nearest red (contaminated) barrel
2. Navigate to barrel using simple control
3. Pick up barrel when close enough
4. Navigate to green collection zone
5. Offload barrel in zone
6. Monitor contamination and decontaminate if needed
7. Repeat

#### 2. data_logger.py
**Purpose:** Log experimental data to CSV files

**Data Logged:**
- `counter`: Iteration number
- `red_count`: Contaminated barrels collected
- `blue_count`: Non-contaminated barrels collected
- `total_count`: Total barrels collected
- `average_radiation_level`: Mean robot contamination
- `total_radiation_level`: Sum of all robot contamination

**Output:** `<data_log_path>/<data_log_filename>_<random_seed>.csv`

#### 3. solution_launch.py
**Purpose:** Launch the complete system

**Key Functions:**
- Includes `assessment.launch.py` (simulation environment)
- Spawns robot_controller nodes for each robot
- Spawns data_logger node
- Configures all system parameters

## How the Code is Executed

### Launch Process

1. **Simulation Setup**
   ```
   solution_launch.py
   ├── Includes assessment.launch.py
   │   ├── Starts Gazebo with world
   │   ├── Spawns barrels (red=contaminated, blue=clean)
   │   ├── Creates zones (green=collection, cyan=decontamination)
   │   ├── Starts barrel_manager node
   │   └── Spawns TurtleBot3 robots
   └── For each robot:
       ├── Spawns robot_controller node (your code)
       ├── Starts visual_sensor node (color detection)
       ├── Starts dynamic_mask node (LiDAR filtering)
       └── Optionally starts Nav2 stack
   ```

2. **Robot Controller Initialization**
   ```python
   def __init__(self):
       # Read initial pose parameters
       self.initial_x = self.get_parameter('x')
       self.initial_y = self.get_parameter('y')
       self.initial_yaw = self.get_parameter('yaw')
       
       # Create timer for control loop (10 Hz)
       self.timer = self.create_timer(0.1, self.control_loop)
   ```

3. **Control Loop Execution**
   ```python
   def control_loop(self):
       # YOUR CODE HERE
       # 1. Read sensor data from topics
       # 2. Process barrel detections
       # 3. Make navigation decisions
       # 4. Call services to manipulate barrels
       # 5. Coordinate with other robots
   ```

### Typical Execution Flow

```
Start
  ↓
Robot spawns at initial pose
  ↓
control_loop() called at 10 Hz
  ↓
Read /robotX/barrels → Detect contaminated items
  ↓
Navigate to nearest barrel
  ↓
When close, call /pick_up_item service
  ↓
Barrel attached → Robot tows it
  ↓
Navigate to green collection zone
  ↓
When in zone, call /offload_item service
  ↓
Barrel deposited → Score updated
  ↓
If robot contaminated (towed red barrel):
  ├── Navigate to cyan decontamination zone
  └── Call /decontaminate service
  ↓
Repeat until experiment_duration expires
```

## Running the Solution

### Method 1: Using rcutil.py (Recommended)

```bash
# List available scenarios
./rcutil.py list-scenarios

# Run a specific scenario
./rcutil.py run-scenario "Scenario 1 - Single Robot Test"
```

### Method 2: Direct ROS2 Launch

```bash
# Build workspace first
cd /workspaces/AURO2025
colcon build --symlink-install
source install/setup.bash

# Launch with default parameters
ros2 launch solution solution_launch.py

# Launch with custom parameters
ros2 launch solution solution_launch.py \
    num_robots:=2 \
    use_nav2:=true \
    sensor_noise:=false \
    experiment_duration:=600
```

## Scenario Configuration

Scenarios are defined in `.devcontainer/devcontainer.json`:

```json
{
  "customizations": {
    "auro": {
      "scenarios": [
        {
          "name": "Scenario Name",
          "description": "Description of what this tests",
          "parameters": {
            "num_robots": "2",
            "sensor_noise": "false",
            // ... other parameters
          }
        }
      ]
    }
  }
}
```

### Required Parameters (Must be present in all scenarios):
- `num_robots`: Number of robots (1-3)
- `random_seed`: Barrel distribution seed
- `experiment_duration`: Time limit in seconds
- `use_nav2`: Use ROS2 Nav2 stack
- `sensor_noise`: Enable sensor noise
- `use_rviz`: Launch RViz visualization
- `visualise_sensors`: Show sensor data in Gazebo
- `odometry_source`: "WORLD" or "ENCODER"
- `barrels`: Enable barrel manager
- `headless`: Run Gazebo without GUI
- `limit_real_time_factor`: Limit to real-time
- `wait_for_barrels`: Wait for barrels before spawning robots
- `vision_sensor_skip_frames`: Skip similar frames
- `vision_sensor_frame_divider`: Frame processing rate
- `vision_sensor_debug`: Publish debug images
- `initial_pose_file`: Path to poses YAML
- `initial_pose_package`: Package containing poses

## Development Guidelines

### What You CAN Modify:
✅ Everything in `solution/` package
✅ Add new Python files in `solution/solution/`
✅ Modify `robot_controller.py` completely
✅ Extend `data_logger.py`
✅ Add parameters to `solution_launch.py` (keep existing ones)
✅ Modify Nav2 parameters
✅ Create additional ROS2 packages
✅ Add dependencies to devcontainer.json

### What You CANNOT Modify:
❌ `assessment/` package
❌ `assessment_interfaces/` package
❌ `gazebo_ros_link_attacher/` package
❌ `ItemRequest.srv` definition
❌ Remove existing parameters from `solution_launch.py`

## Adding Dependencies

### Python Packages (pip)
Edit `.devcontainer/devcontainer.json`:
```json
{
  "customizations": {
    "auro": {
      "pip": ["numpy", "scipy", "sklearn"]
    }
  }
}
```

### Ubuntu Packages (apt)
Edit `.devcontainer/devcontainer.json`:
```json
{
  "customizations": {
    "auro": {
      "apt": ["ros-humble-some-package"]
    }
  }
}
```

Then run: `./rcutil.py install-dependencies`

## ROS2 Topics Reference

### Published by Visual Sensor (per robot)
- `/robotX/barrels` (BarrelList) - Detected barrels with position, size, color
- `/robotX/zones` (ZoneList) - Detected zones with position, size, color

### Published by Simulation
- `/barrel_log` (BarrelLog) - Collection statistics
- `/barrel_holders` (BarrelHolders) - Which robot holds which barrel
- `/radiation_levels` (RadiationList) - Contamination levels

### Services Available
- `/pick_up_item` (ItemRequest) - Attach barrel to robot
- `/offload_item` (ItemRequest) - Detach barrel from robot
- `/decontaminate` (ItemRequest) - Remove robot contamination

## Testing Your Solution

```bash
# Check submission validity
./rcutil.py check-submission

# Build workspace
./rcutil.py build

# Clean workspace
./rcutil.py clean

# Run with visualization for debugging
ros2 launch solution solution_launch.py \
    num_robots:=1 \
    use_rviz:=true \
    headless:=false \
    vision_sensor_debug:=true
```

## Performance Metrics

Your solution will be evaluated on:
- **Efficiency**: Total barrels collected per unit time
- **Contamination Management**: Minimize robot contamination levels
- **Reliability**: Consistent performance across different random seeds
- **Scalability**: Performance with 1, 2, and 3 robots

## Submission Checklist

- [ ] All scenarios defined in `.devcontainer/devcontainer.json`
- [ ] Using 'auro-vnc' configuration
- [ ] All required parameters present in each scenario
- [ ] Robot count ≤ 3 in all scenarios
- [ ] Dependencies listed in devcontainer.json
- [ ] Code runs with `./rcutil.py check-submission`
- [ ] README describes implementation
- [ ] Data logging configured properly

## Common Issues

### Issue: Robot doesn't move
- Check if control_loop is publishing velocity commands
- Verify Nav2 is configured if using it
- Check topic namespaces (/robot1/cmd_vel)

### Issue: Can't pick up barrels
- Ensure robot is close enough to barrel (< 0.5m typically)
- Check service call includes correct robot_id
- Verify barrel is not already attached to another robot

### Issue: Barrels don't count when offloaded
- Barrel must be offloaded within zone boundaries
- Check /barrel_log topic for confirmation
- Verify zone detection is working (/robotX/zones)

### Issue: Contamination increasing
- Red barrels contaminate robots while being towed
- Must visit cyan decontamination zone and call /decontaminate service
- Monitor /radiation_levels topic

## Support and Resources

- **ROS2 Humble Documentation**: https://docs.ros.org/en/humble/
- **Nav2 Documentation**: https://docs.nav2.org/
- **TurtleBot3 Manual**: https://emanual.robotis.com/docs/en/platform/turtlebot3/
- **Assessment README**: `../assessment/README.md`

## License

This is an academic assessment project for the University of York AURO course 2025.
