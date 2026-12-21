from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess

URDF = '/ros2_ws/src/Tienkung_URDF/tiangong2pro_urdf/urdf/tiangong2.0_pro_with_hands.urdf'

def generate_launch_description():
    with open(URDF) as f:
        robot_description = f.read()

    rsp = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],
        remappings=[('joint_states', 'tg2_joints')],
    )

    relay = ExecuteProcess(
        cmd=['python3', '/root/relay.py'],
        output='screen',
    )

    fingers = ExecuteProcess(
        cmd=['python3', '/root/finger_map.py'],
        output='screen',
    )

    return LaunchDescription([rsp, relay, fingers])