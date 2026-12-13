# Copyright 2026 TU Dortmund University
# SPDX-License-Identifier: Apache-2.0
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    package_share = get_package_share_directory('robochief_description')

    # Create the launch configuration variables
    use_sim_time = LaunchConfiguration('use_sim_time')
    urdf_file = LaunchConfiguration('urdf_file')
    namespace = LaunchConfiguration('namespace')
    prefix = LaunchConfiguration('prefix')

    # Declare the launch arguments
    declare_use_sim_time_cmd = DeclareLaunchArgument(
        'use_sim_time',
        default_value='false',
        description='Use simulation (Gazebo) clock if true')
    declare_urdf_file_cmd = DeclareLaunchArgument(
        'urdf_file',
        default_value=os.path.join(package_share, 'urdf', 'robochief.xacro'),
        description='Full path to the urdf file to use for launched nodes')
    declare_namespace_cmd = DeclareLaunchArgument(
        'namespace',
        default_value='',
        description='Top-level namespace')
    declare_prefix_cmd = DeclareLaunchArgument(
        'prefix',
        default_value=[namespace, '/'],
        description='TF prefix')

    return LaunchDescription([
        declare_use_sim_time_cmd,
        declare_urdf_file_cmd,
        declare_namespace_cmd,
        declare_prefix_cmd,

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            namespace=namespace,
            output='screen',
            parameters=[{
                'use_sim_time': use_sim_time,
                'robot_description': ParameterValue(
                    Command(['xacro ', urdf_file]), value_type=str),
                'frame_prefix': prefix
            }]),
    ])
