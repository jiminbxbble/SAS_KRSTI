#!/usr/bin/env python3
import rospy
import signal
import sys
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

# === Fungsi untuk menangani Ctrl + C ===
def signal_handler(sig, frame):
    rospy.loginfo("Program dihentikan dengan Ctrl + C")
    rospy.signal_shutdown("Dihentikan oleh pengguna")
    sys.exit(0)

def publish_joint_trajectory():
    pub = rospy.Publisher('dynamixel_workbench/joint_trajectory', JointTrajectory, queue_size=10)
    rospy.init_node('joint_traj_publisher', anonymous=True)

    # Tangani sinyal Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)

    joint_names = [
        "Joint1", "Joint10", "Joint11", "Joint12", "Joint13", "Joint14",
        "Joint2", "Joint3", "Joint4", "Joint5", "Joint6", "Joint7", "Joint8", "Joint9"
    ]

    # Daftar semua posisi untuk 19 SEQ (dari XML-mu)
    all_positions = [
        # ========== SEQ 1 : DUDUK ==========
        [0.0, 1.95, -1.175, 1.175, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.775, -0.775, -1.95],
        # ========== SEQ 2 : JONGKOK ==========
        [0, 1.4, -0.85, 0.85, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.55, -0.55, -1.4],
        # ========== SEQ 3 : BERDIRI STABIL ==========
        [0.0, 0.47, -0.24, 0.22, 0.017, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.21, -0.21, -0.47],
        # ========== SEQ 4 : MIRING_KANAN_JALAN_1_COWOK ==========
        [0.270, 0.862, -0.704, 0.614, 0.270, 0.302, 0.0, -0.008, -0.005, 0.164, 0.170, 0.270, -0.209, -0.971],
        # ========== SEQ 5 : ANGKAT_KIRI_JALAN_2_COWOK ==========
        [0.097, 1.646, -0.678, 0.888, 0.296, 0.163, -0.348, 0.347, 0.345, 0.166, 0.233, 0.172, -0.724, -0.890],
        # ========== SEQ 6 : TURUN_KIRI_JALAN_3_COWOK ==========
        [0.095, 0.807, -0.678, 0.419, 0.299, 0.324, -0.348, 0.356, 0.345, 0.160, 0.207, 0.172, -0.354, -0.890],
        # ========== SEQ 7 : LURUS_JALAN_4_COWOK ==========
        [-0.002, 1.365, -0.908, 0.701, -0.008, -0.008, -0.348, 0.357, 0.353, 0.006, 0.002, 0.324, -0.594, -1.318],
        # ========== SEQ 8 : MIRING_KIRI_JALAN_5_COWOK ==========
        [-0.273, 0.857, -0.454, 0.453, -0.295, -0.253, -0.350, 0.327, 0.354, -0.169, -0.098, 0.158, -0.376, -0.678],
        # ========== SEQ 9 : ANGKAT_KANAN_JALAN_6_COWOK ==========
        [-0.106, 0.884, -0.649, 0.658, -0.164, -0.247, 0.345, -0.348, -0.347, -0.225, -0.110, 0.535, -0.173, -1.200],
        # ========== SEQ 10 : TURUN_KANAN_JALAN_7_COWOK ==========
        [-0.100, 0.882, -0.552, 0.658, -0.313, -0.256, 0.345, -0.354, -0.347, -0.218, -0.104, 0.235, -0.172, -0.844],
        # ========== SEQ 11 : LURUS_JALAN_8_COWOK ==========
        [-0.009, 1.335, -0.916, 0.996, -0.006, -0.008, 0.345, -0.356, -0.348, 0.003, 0.0, 0.428, -0.327, -1.328],
        # ========== SEQ 12 : MIRING_KANAN_JALAN_1_COWOK ==========
        [0.095, 0.683, -0.462, 0.448, 0.267, 0.301, 0.347, -0.351, -0.334, 0.097, 0.166, 0.373, -0.166, -0.871],
        # ========== SEQ 13 : ANGKAT_KIRI_JALAN_2_COWOK ==========
        [0.198, 1.198, -0.660, 0.647, 0.264, 0.163, -0.350, 0.344, 0.354, 0.104, 0.222, 0.172, -0.534, -0.894],
        # ========== SEQ 14 : TURUN_KIRI_JALAN_3_COWOK ==========
        [0.199, 0.699, -0.661, 0.373, 0.265, 0.347, -0.350, 0.345, 0.348, 0.104, 0.206, 0.170, -0.302, -0.893],
        # ========== SEQ 15 : LURUS_JALAN_4_COWOK ==========
        [0.201, 1.493, -1.032, 0.805, -0.008, -0.002, -0.350, 0.345, 0.342, 0.003, 0.002, 0.359, -0.658, -1.414],
        # ========== SEQ 16 : MIRING_KIRI_JALAN_5_COWOK ==========
        [0.181, 0.871, -0.456, 0.454, -0.299, -0.267, -0.350, 0.330, 0.357, -0.167, -0.097, 0.156, -0.377, -0.686],
        # ========== SEQ 17 : ANGKAT_KANAN_JALAN_6_COWOK ==========
        [0.173, 0.884, -0.649, 0.664, -0.164, -0.258, 0.347, -0.350, -0.347, -0.225, -0.112, 0.532, -0.173, -1.200],
        # ========== SEQ 18 : TURUN_KANAN_JALAN_7_COWOK ==========
        [0.175, 0.884, -0.422, 0.664, -0.308, -0.256, 0.347, -0.354, -0.348, -0.218, -0.112, 0.368, -0.173, -0.856],
        # ========== SEQ 19 : LURUS_JALAN_8_COWOK ==========
        [0.184, 1.333, -0.772, 0.997, -0.005, -0.003, 0.347, -0.359, -0.353, 0.003, 0.0, 0.597, -0.327, -1.378],
    ]

    # Kirim semua pose satu per satu
    rate = rospy.Rate(1/8.0)  # Delay 5 detik per gerakan
    for i, pos in enumerate(all_positions, start=1):
        if rospy.is_shutdown():
            break  # Keluar jika ROS dimatikan atau Ctrl+C ditekan

        traj = JointTrajectory()
        traj.header.seq = i
        traj.header.frame_id = "Link1"
        traj.header.stamp = rospy.Time.now()
        traj.joint_names = joint_names

        point = JointTrajectoryPoint()
        point.positions = pos
        point.velocities = [0.0]*14
        point.accelerations = [0.0]*14
        point.time_from_start = rospy.Duration(0.0)

        traj.points.append(point)
        pub.publish(traj)

        rospy.loginfo(f"Published seq: {i}")
        rate.sleep()

    rospy.loginfo("Semua 13 pose sudah dikirim!")
    rospy.loginfo("Tekan Ctrl+C untuk keluar atau hentikan ROS node.")

    rospy.spin()

if __name__ == '__main__':
    try:
        publish_joint_trajectory()
    except rospy.ROSInterruptException:
        rospy.loginfo("Program dihentikan oleh ROS.")
    except KeyboardInterrupt:
        rospy.loginfo("Program dihentikan oleh pengguna (Ctrl+C).")
