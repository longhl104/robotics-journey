from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
        ),
        Node(
            package='learning_tf2_py',
            executable='dynamic_tf2_broadcaster',
            name='broadcaster1',
            parameters=[
                {'turtlename': 'turtle1'},
            ],
        ),
        Node(
            package='learning_tf2_py',
            executable='dynamic_tf2_broadcaster',
            name='broadcaster2',
            parameters=[
                {'turtlename': 'turtle2'},
            ],
        ),
        Node(
            package='learning_tf2_py',
            executable='turtle_tf2_time_travel_listener',
            name='listener',
            parameters=[
                {'target_frame': 'carrot1'},
            ],
        ),
        Node(
            package='learning_tf2_py',
            executable='fixed_frame_tf2_broadcaster',
            name='fixed_broadcaster',
        ),
    ])
