#!/usr/bin/env python3
"""Simple working robot controller for AURO2025"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from assessment_interfaces.msg import BarrelList, ZoneList, Radiation
from auro_interfaces.srv import ItemRequest
import math


class SimpleRobot(Node):
    def __init__(self):
        super().__init__('robot_controller')
        
        # State
        self.state = 'SEARCH'
        self.target_barrel = None
        self.has_barrel = False
        self.contaminated = False
        
        # Subscribers
        self.create_subscription(BarrelList, '/robot1/barrels', self.barrel_callback, 10)
        self.create_subscription(ZoneList, '/robot1/zones', self.zone_callback, 10)
        self.create_subscription(Radiation, '/radiation_levels', self.radiation_callback, 10)
        
        # Publisher
        self.cmd_vel_pub = self.create_publisher(Twist, '/robot1/cmd_vel', 10)
        
        # Service clients
        self.pickup_client = self.create_client(ItemRequest, '/pick_up_item')
        self.offload_client = self.create_client(ItemRequest, '/offload_item')
        self.decon_client = self.create_client(ItemRequest, '/decontaminate')
        
        # Data
        self.barrels = []
        self.zones = []
        
        # Control timer
        self.create_timer(0.1, self.control_loop)
        
        self.get_logger().info("✓ Simple Robot Controller Started!")
        
    def barrel_callback(self, msg):
        self.barrels = msg.barrels
        
    def zone_callback(self, msg):
        self.zones = msg.zones
        
    def radiation_callback(self, msg):
        self.contaminated = msg.is_contaminated
        
    def move_toward(self, x, y, size_threshold=150):
        """Move toward object in camera view"""
        # Center of camera
        cx = 320
        cy = 240
        
        # Calculate error from center
        error_x = x - cx
        
        # Create movement command
        cmd = Twist()
        
        # If object small (far away), move forward
        if abs(error_x) > 30:
            # Turn toward object
            cmd.angular.z = -float(error_x) * 0.003
            cmd.linear.x = 0.15
        elif size_threshold > 0:
            # Check if close enough
            if hasattr(self, 'last_barrel_size') and self.last_barrel_size < size_threshold:
                # Keep moving forward
                cmd.linear.x = 0.15
            else:
                # Close enough - stop
                cmd.linear.x = 0.0
                cmd.angular.z = 0.0
                self.cmd_vel_pub.publish(cmd)
                return True
        else:
            # For zones (no size check)
            cmd.linear.x = 0.15
            
        self.cmd_vel_pub.publish(cmd)
        return False
        
    def stop(self):
        """Stop the robot"""
        cmd = Twist()
        self.cmd_vel_pub.publish(cmd)
        
    def call_service(self, client, robot_id='robot1'):
        """Call a service"""
        if not client.wait_for_service(timeout_sec=0.5):
            return False
            
        request = ItemRequest.Request()
        request.robot_id = robot_id
        
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future, timeout_sec=2.0)
        
        if future.done() and future.result() is not None:
            return future.result().success
        return False
        
    def control_loop(self):
        """Main control loop"""
        
        if self.state == 'SEARCH':
            self.get_logger().info('🔍 Searching for barrels...', throttle_duration_sec=2.0)
            
            # Find red (contaminated) barrels
            red_barrels = [b for b in self.barrels if b.colour == 'red']
            
            if red_barrels:
                # Pick largest (closest) barrel
                self.target_barrel = max(red_barrels, key=lambda b: b.size)
                self.state = 'APPROACH_BARREL'
                self.get_logger().info(f'🎯 Target acquired! Size={self.target_barrel.size}')
            else:
                # Spin to search
                cmd = Twist()
                cmd.angular.z = 0.3
                self.cmd_vel_pub.publish(cmd)
                
        elif self.state == 'APPROACH_BARREL':
            if self.target_barrel:
                self.last_barrel_size = self.target_barrel.size
                
                # Move toward barrel until close
                if self.move_toward(self.target_barrel.x, self.target_barrel.y, size_threshold=120):
                    self.stop()
                    self.state = 'PICKUP'
                    self.get_logger().info('📍 Reached barrel! Attempting pickup...')
            else:
                self.state = 'SEARCH'
                
        elif self.state == 'PICKUP':
            self.stop()
            self.get_logger().info('🤖 Calling pickup service...')
            
            if self.call_service(self.pickup_client):
                self.has_barrel = True
                self.state = 'FIND_ZONE'
                self.get_logger().info('✅ Barrel picked up!')
            else:
                # Failed - try again or find new barrel
                self.state = 'SEARCH'
                self.get_logger().warn('❌ Pickup failed, searching again')
                
        elif self.state == 'FIND_ZONE':
            if self.contaminated:
                # Find cyan decontamination zone
                self.get_logger().info('☢️ Contaminated! Finding decon zone...', throttle_duration_sec=2.0)
                cyan_zones = [z for z in self.zones if z.colour == 'cyan']
                if cyan_zones:
                    self.target_zone = cyan_zones[0]
                    self.state = 'APPROACH_DECON'
            else:
                # Find green collection zone
                self.get_logger().info('📦 Finding collection zone...', throttle_duration_sec=2.0)
                green_zones = [z for z in self.zones if z.colour == 'green']
                if green_zones:
                    self.target_zone = green_zones[0]
                    self.state = 'APPROACH_COLLECTION'
                    
        elif self.state == 'APPROACH_DECON':
            if hasattr(self, 'target_zone'):
                self.move_toward(self.target_zone.x, self.target_zone.y, size_threshold=0)
                
                # Check if in zone (zone fills most of screen)
                if self.target_zone.size > 400:
                    self.stop()
                    self.state = 'DECONTAMINATE'
                    self.get_logger().info('🧼 In decon zone, decontaminating...')
            else:
                self.state = 'FIND_ZONE'
                
        elif self.state == 'DECONTAMINATE':
            self.stop()
            
            if self.call_service(self.decon_client):
                self.contaminated = False
                self.state = 'FIND_ZONE'
                self.get_logger().info('✅ Decontaminated!')
            else:
                self.get_logger().warn('❌ Decon failed')
                self.state = 'FIND_ZONE'
                
        elif self.state == 'APPROACH_COLLECTION':
            if hasattr(self, 'target_zone'):
                self.move_toward(self.target_zone.x, self.target_zone.y, size_threshold=0)
                
                # Check if in zone
                if self.target_zone.size > 400:
                    self.stop()
                    self.state = 'DEPOSIT'
                    self.get_logger().info('📥 In collection zone, depositing...')
            else:
                self.state = 'FIND_ZONE'
                
        elif self.state == 'DEPOSIT':
            self.stop()
            
            if self.call_service(self.offload_client):
                self.has_barrel = False
                self.state = 'SEARCH'
                self.get_logger().info('✅ Barrel deposited! Searching for next...')
            else:
                self.get_logger().warn('❌ Deposit failed')
                self.state = 'FIND_ZONE'


def main(args=None):
    rclpy.init(args=args)
    robot = SimpleRobot()
    
    try:
        rclpy.spin(robot)
    except KeyboardInterrupt:
        pass
    finally:
        robot.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
