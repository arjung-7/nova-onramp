from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package = 'controller2',
            executable = 'Change',
            namespace = 'turtlesim',
        ),
        Node(
            package = 'controller2',
            executable = 'NPCNode',
            namespace = 'turtlesim',
        )
    ])