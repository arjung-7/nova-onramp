from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package = 'turtlesim',
            namespace = 'turtlesim',
            executable = 'turtlesim_node',
            name = 'sim',
        ),
        Node(
            package = 'controller',
            executable = 'MoveToGoal',
            namespace = 'turtlesim',
            output = 'screen',
        ),
        ExecuteProcess(
            cmd=[[
                'ros2 service call /turtlesim/spawn turtlesim/srv/Spawn ',
                '"{x: 2, y: 2, theta: 0.2}"'
            ]],
            shell = True
        )
    ])