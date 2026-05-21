#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

# 1. SEMUANYA DIBUNGKUS DALAM CLASS
class RobotTariNode(Node):
    def __init__(self):
        super().__init__('joint_traj_publisher')
        
        # 2. ALAMAT PUBLISHER BERUBAH KE ROS2_CONTROL
        self.publisher_ = self.create_publisher(
            JointTrajectory, 
            '/joint_trajectory_controller/joint_trajectory', 
            10
        )
        
        # Harta karun kamu tetap di sini!
        self.joint_names = ["Joint1", "Joint10", ...] 
        self.all_positions = [ [0.0, 1.95, ...], ... ]
        
        # 3. PENGGANTI rospy.Rate -> Pake Timer
        timer_period = 8.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.seq_index = 0

    # 4. LOGIKA PENGIRIMAN DATA MASUK KE CALLBACK
    def timer_callback(self):
        if self.seq_index < len(self.all_positions):
            traj = JointTrajectory()
            traj.joint_names = self.joint_names
            
            # Waktu ala ROS 2
            traj.header.stamp = self.get_clock().now().to_msg() 
            
            point = JointTrajectoryPoint()
            point.positions = self.all_positions[self.seq_index]
            # Format durasi ROS 2
            point.time_from_start = Duration(sec=0, nanosec=0) 
            
            traj.points.append(point)
            self.publisher_.publish(traj)
            
            self.get_logger().info(f'Published seq: {self.seq_index + 1}')
            self.seq_index += 1
        else:
            self.get_logger().info('Semua pose sudah dikirim!')

# 5. CARA JALANINNYA
def main(args=None):
    rclpy.init(args=args)
    robot_tari = RobotTariNode()
    
    try:
        rclpy.spin(robot_tari)
    except KeyboardInterrupt:
        pass
    finally:
        robot_tari.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
