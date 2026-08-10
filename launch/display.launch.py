from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, TimerAction
from launch.substitutions import LaunchConfiguration
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


GRIPPERS = {
    'egp64': {
        'description': 'egp64_gripper.urdf',
        'base_link': 'egp64_base_link',
    },
    'egu50': {
        'description': 'egu_50_gripper.xacro',
        'base_link': 'egu50_housing',
    },
    'egu50_jaws': {
        'description': 'egu_50_gripper_jaws.xacro',
        'base_link': 'egu50_base_link',
    },
    'ezu30': {
        'description': 'ezu_30_gripper.xacro',
        'base_link': 'ezu_gba_30_housing',
    },
}


def launch_setup(context, *args, **kwargs):
    gripper = LaunchConfiguration('gripper').perform(context)
    gripper_config = GRIPPERS[gripper]
    pkg_share = FindPackageShare('schunk_gripper_description')
    urdf_path = PathJoinSubstitution([
        pkg_share,
        'urdf',
        gripper_config['description']
    ])
    rviz_config_path = PathJoinSubstitution([
        pkg_share,
        'rviz',
        'rviz_config.rviz'
    ])
    robot_description = Command(['xacro', ' ', urdf_path])

    return [
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': ParameterValue(robot_description, value_type=str)}],
            output='screen'
        ),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            arguments=['0', '0', '0', '0', '0', '0', 'world', gripper_config['base_link']]
        ),
        TimerAction(
            period=1.0,
            actions=[
                Node(
                    package='rviz2',
                    executable='rviz2',
                    name='rviz2',
                    arguments=['-d', rviz_config_path],
                    output='screen'
                )
            ]
        )
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'gripper',
            default_value='egp64',
            choices=list(GRIPPERS.keys()),
            description='Gripper model to display in RViz.'
        ),
        OpaqueFunction(function=launch_setup),
    ])
