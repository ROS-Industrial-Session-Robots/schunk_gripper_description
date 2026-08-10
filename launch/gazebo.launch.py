from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


GRIPPERS = {
    'egp64': 'egp64_gripper.urdf',
    'egu50': 'egu_50_gripper.xacro',
    'egu50_jaws': 'egu_50_gripper_jaws.xacro',
    'ezu30': 'ezu_30_gripper.xacro',
}


def launch_setup(context, *args, **kwargs):
    gripper = LaunchConfiguration('gripper').perform(context)
    pkg_share = FindPackageShare('schunk_gripper_description')
    gazebo_launch = PathJoinSubstitution([
        FindPackageShare('gazebo_ros'),
        'launch',
        'gazebo.launch.py'
    ])
    urdf_path = PathJoinSubstitution([
        pkg_share,
        'urdf',
        GRIPPERS[gripper]
    ])
    robot_description = Command(['xacro', ' ', urdf_path])

    return [
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(gazebo_launch)
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': ParameterValue(robot_description, value_type=str)}],
            output='screen'
        ),
        Node(
            package='gazebo_ros',
            executable='spawn_entity.py',
            arguments=['-entity', gripper, '-topic', '/robot_description'],
            output='screen'
        )
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'gripper',
            default_value='egp64',
            choices=list(GRIPPERS.keys()),
            description='Gripper model to spawn in Gazebo.'
        ),
        OpaqueFunction(function=launch_setup),
    ])
