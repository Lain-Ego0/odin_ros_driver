import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    package_dir = get_package_share_directory('odin_ros_driver')
    base_launch = os.path.join(package_dir, 'launch', 'odin1_ros2.launch.py')
    default_config = os.path.join(package_dir, 'config', 'control_command_mapping_ros2.yaml')
    default_rviz = os.path.join(package_dir, 'config', 'odin_ros2.rviz')

    config_file_arg = DeclareLaunchArgument(
        'config_file',
        default_value=default_config,
        description='Path to the ROS2 mapping config YAML file'
    )
    rviz_config_arg = DeclareLaunchArgument(
        'rviz_config',
        default_value=default_rviz,
        description='Path to RViz2 config file'
    )

    mapping_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(base_launch),
        launch_arguments={
            'config_file': LaunchConfiguration('config_file'),
            'rviz_config': LaunchConfiguration('rviz_config'),
        }.items()
    )

    return LaunchDescription([
        config_file_arg,
        rviz_config_arg,
        mapping_launch,
    ])
