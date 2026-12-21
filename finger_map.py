#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import JointState

FINGER_UPPER = 1.333   # URDF upper limit of the four long fingers
THUMB2_UPPER = 0.48    # URDF upper limit of thumb_2 (pitch)
FINGERS = ['little', 'ring', 'middle', 'index']  # hand order: pinky, ring, middle, index (unconfirmed)

def clamp01(x):
    return min(max(x, 0.0), 1.0)

class FingerMap(Node):
    def __init__(self):
        super().__init__('finger_map')
        self.pub = self.create_publisher(JointState, '/tg2_fingers', 10)
        for side in ('left', 'right'):
            names = [f'{side}_{f}_1_joint' for f in FINGERS] + [f'{side}_thumb_2_joint']
            topic = f'/inspire_hand/state/{side}_hand'
            self.create_subscription(
                JointState, topic,
                lambda m, names=names: self.cb(m, names),
                qos_profile_sensor_data)

    def cb(self, m, names):
        v = list(m.position)
        out = JointState()
        out.header.stamp = self.get_clock().now().to_msg()
        out.name = names
        # hand 0 = closed, 1 = open; URDF 0 = open, upper limit = closed
        out.position = [(1.0 - clamp01(x)) * FINGER_UPPER for x in v[:4]]
        out.position.append((1.0 - clamp01(v[4])) * THUMB2_UPPER)  # thumb bend (value 5), unconfirmed
        self.pub.publish(out)

rclpy.init()
rclpy.spin(FingerMap())
