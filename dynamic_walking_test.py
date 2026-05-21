#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from sensor_msgs.msg import Imu
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration

class DynamicWalkingNode(Node):
    def __init__(self):
        super().__init__('dynamic_walking_controller')
        
        # 1. BIKIN KUPING (SUBSCRIBER) BUAT DENGERIN IMU
        self.imu_subscription = self.create_subscription(
            Imu,
            '/imu/data', # Topik tempat sensor IMU mengirim data
            self.imu_callback,
            10
        )
        
        # 2. BIKIN KURIR VIP (ACTION CLIENT) KE DYNAMIXEL
        self.action_client = ActionClient(
            self, 
            FollowJointTrajectory, 
            '/joint_trajectory_controller/follow_joint_trajectory'
        )

        # Variabel untuk nyimpen data kemiringan
        self.current_pitch = 0.0 # Kemiringan depan-belakang
        self.current_roll = 0.0  # Kemiringan kiri-kanan
        
        # Target keseimbangan (0.0 = tegak lurus sempurna)
        self.target_pitch = 0.0
        
        # Nilai dasar P (Proportional) untuk koreksi
        self.kp_balance = 0.5 

        self.get_logger().info('Sistem Dynamic Walking Aktif. Menunggu IMU...')

    # 3. FUNGSI INI AKAN JALAN TERUS SETIAP KALI IMU NGIRIM DATA
    def imu_callback(self, msg):
        # Ambil data akselerasi (simplifikasi untuk contoh)
        acc_x = msg.linear_acceleration.x
        acc_y = msg.linear_acceleration.y
        acc_z = msg.linear_acceleration.z
        
        # (Di dunia nyata, di sini ada rumus konversi Quaternion ke Euler / Pitch-Roll)
        self.current_pitch = acc_x # Anggap ini sudah dikonversi jadi kemiringan depan/belakang
        
        # Hitung Error: Seberapa miring badannya dari titik tegak?
        error_pitch = self.target_pitch - self.current_pitch
        
        # Hitung Kompensasi (Rumus PID paling sederhana)
        # Kalau badan miring ke depan, pergelangan kaki harus menekan ke belakang
        ankle_correction = error_pitch * self.kp_balance
        
        # 4. KIRIM HASIL KOREKSI KE KAKI ROBOT
        self.send_correction_to_legs(ankle_correction)

    def send_correction_to_legs(self, correction_value):
        # Pastikan manajer ros2_control sudah siap
        if not self.action_client.wait_for_server(timeout_sec=1.0):
            return

        goal_msg = FollowJointTrajectory.Goal()
        goal_msg.trajectory.joint_names = ["Joint6", "Joint12"] # Misal ini motor pergelangan kaki

        # Bikin titik gerakan (Trajectory Point) baru yang sudah dikoreksi
        point = JointTrajectoryPoint()
        
        # Posisi normal Ankle (0.0) ditambah nilai koreksi dari IMU
        point.positions = [0.0 + correction_value, 0.0 - correction_value]
        
        # Harus dieksekusi super cepat (misal 0.05 detik) biar nggak telat
        point.time_from_start = Duration(sec=0, nanosec=50000000) 

        goal_msg.trajectory.points = [point]

        # Kirim perintah secara asinkron
        self.action_client.send_goal_async(goal_msg)
        self.get_logger().info(f'Koreksi Ankle: {correction_value:.3f}')

def main(args=None):
    rclpy.init(args=args)
    node = DynamicWalkingNode()
    
    try:
        rclpy.spin(node) # Bikin program muter terus tanpa henti
    except KeyboardInterrupt:
        node.get_logger().info('Dimatikan oleh Fiqah (Ctrl+C)')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
