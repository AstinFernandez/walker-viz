from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import SetEnvironmentVariable
import os

here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, 'fastdds.xml')

def generate_launch_description():
    export = SetEnvironmentVariable(
        'FASTRTPS_DEFAULT_PROFILES_FILE', path
    )

    rviz2 = Node(
        package='rviz2',
        executable='rviz2',
    )

    return LaunchDescription([export, rviz2])