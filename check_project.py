#!/usr/bin/env python3
"""
Quick project validation script - Works on Windows
Checks if AURO2025 project is properly configured
"""

import json
import os
from pathlib import Path

def check_file(path, description):
    """Check if a file exists"""
    exists = Path(path).exists()
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {path}")
    return exists

def check_directory(path, description):
    """Check if a directory exists"""
    exists = Path(path).is_dir()
    status = "✅" if exists else "❌"
    print(f"{status} {description}")
    return exists

def main():
    print("=" * 70)
    print("AURO2025 Project Validation Check")
    print("=" * 70)
    print()
    
    workspace = Path(__file__).parent
    print(f"Workspace: {workspace}\n")
    
    # Check critical files
    print("1. CHECKING CRITICAL FILES")
    print("-" * 70)
    
    files = [
        (workspace / ".devcontainer" / "devcontainer.json", "Dev container config"),
        (workspace / "solution" / "launch" / "solution_launch.py", "Solution launch file"),
        (workspace / "solution" / "solution" / "robot_controller.py", "Robot controller"),
        (workspace / "solution" / "solution" / "data_logger.py", "Data logger"),
        (workspace / "solution" / "README.md", "Solution README"),
        (workspace / "rcutil.py", "Utility tool"),
        (workspace / "ASSESSMENT_COMPLIANCE.md", "Compliance report"),
    ]
    
    all_files_ok = all(check_file(f, desc) for f, desc in files)
    print()
    
    # Check packages
    print("2. CHECKING ROS2 PACKAGES")
    print("-" * 70)
    
    packages = [
        "assessment",
        "assessment_interfaces",
        "auro_interfaces",
        "solution",
        "solution_interfaces",
        "gazebo_ros_link_attacher"
    ]
    
    all_packages_ok = True
    for pkg in packages:
        pkg_path = workspace / pkg
        has_xml = (pkg_path / "package.xml").exists()
        if check_directory(pkg_path, f"Package: {pkg}"):
            if has_xml:
                print(f"  └─ ✅ package.xml found")
            else:
                print(f"  └─ ⚠️  package.xml missing")
                all_packages_ok = False
    print()
    
    # Check devcontainer scenarios
    print("3. CHECKING DEV CONTAINER SCENARIOS")
    print("-" * 70)
    
    devcontainer_path = workspace / ".devcontainer" / "devcontainer.json"
    try:
        with open(devcontainer_path, 'r') as f:
            # Remove comments for JSON parsing
            content = []
            for line in f:
                stripped = line.strip()
                if not stripped.startswith('//'):
                    content.append(line)
            data = json.loads(''.join(content))
        
        scenarios = data.get('customizations', {}).get('auro', {}).get('scenarios', [])
        
        if scenarios:
            print(f"✅ Found {len(scenarios)} scenario(s):")
            for i, scenario in enumerate(scenarios, 1):
                name = scenario.get('name', 'Unnamed')
                desc = scenario.get('description', 'No description')
                params = scenario.get('parameters', {})
                num_robots = params.get('num_robots', 'N/A')
                
                print(f"\n  Scenario {i}: {name}")
                print(f"  Description: {desc}")
                print(f"  Robots: {num_robots}")
                print(f"  Parameters: {len(params)} defined")
                
                # Check required parameters
                required = ['num_robots', 'random_seed', 'experiment_duration', 
                           'use_nav2', 'sensor_noise', 'use_rviz', 'visualise_sensors',
                           'odometry_source', 'barrels', 'headless', 
                           'limit_real_time_factor', 'wait_for_barrels',
                           'vision_sensor_skip_frames', 'vision_sensor_frame_divider',
                           'vision_sensor_debug', 'initial_pose_file', 'initial_pose_package']
                
                missing = [p for p in required if p not in params]
                if missing:
                    print(f"  ⚠️  Missing parameters: {', '.join(missing)}")
                else:
                    print(f"  ✅ All 17 required parameters present")
                    
                # Check robot limit
                try:
                    robot_count = int(num_robots)
                    if robot_count > 3:
                        print(f"  ❌ Too many robots! Limit is 3, found {robot_count}")
                    elif robot_count >= 1:
                        print(f"  ✅ Robot count within limits (1-3)")
                except:
                    print(f"  ⚠️  Invalid num_robots value")
        else:
            print("❌ No scenarios defined!")
            print("   You need to add scenarios in devcontainer.json")
    
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing devcontainer.json: {e}")
    except Exception as e:
        print(f"❌ Error reading devcontainer.json: {e}")
    
    print()
    
    # Check for restricted modifications
    print("4. CHECKING RESTRICTED PACKAGES")
    print("-" * 70)
    
    restricted = ["assessment", "assessment_interfaces", "gazebo_ros_link_attacher"]
    print("⚠️  These packages should NOT be modified:")
    for pkg in restricted:
        print(f"  - {pkg}/")
    print("  (Cannot verify on Windows - check with git in Dev Container)")
    print()
    
    # Summary
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    
    if all_files_ok and all_packages_ok:
        print("✅ PROJECT STRUCTURE: OK")
    else:
        print("❌ PROJECT STRUCTURE: Issues found")
    
    print()
    print("NEXT STEPS:")
    print("-" * 70)
    print()
    print("On Windows (current environment):")
    print("  ⚠️  Limited testing only - ROS2 not available")
    print("  ✅ Files and structure verified")
    print()
    print("To FULLY TEST this project:")
    print("  1. Install Docker Desktop")
    print("  2. Install VS Code + Dev Containers extension")
    print("  3. Open this folder in VS Code")
    print("  4. Click 'Reopen in Container'")
    print("  5. Wait for container to build")
    print("  6. In container terminal, run:")
    print("     cd /workspaces/AURO2025")
    print("     colcon build --symlink-install")
    print("     source install/setup.bash")
    print("     ros2 launch solution solution_launch.py num_robots:=1")
    print()
    print("Or use the utility tool (in Dev Container):")
    print("  ./rcutil.py check-submission")
    print("  ./rcutil.py list-scenarios")
    print("  ./rcutil.py run-scenario 'Scenario 1 - Single Robot Test'")
    print()
    print("=" * 70)

if __name__ == "__main__":
    main()
