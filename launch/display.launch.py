# Copyright 2026 TU Dortmund University
# SPDX-License-Identifier: Apache-2.0
"""Convenience launch file for local development: robot_state_publisher +
joint_state_publisher_gui + RViz with a preconfigured view.

On the robot itself use robochief_description.launch.py instead.
"""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    package_share = get_package_share_directory('robochief_description')

    use_joint_state_publisher_gui = LaunchConfiguration('use_joint_state_publisher_gui')

    declare_use_joint_state_publisher_gui_cmd = DeclareLaunchArgument(
        'use_joint_state_publisher_gui',
        default_value='true',
        description='Publish joint states with sliders for all non-fixed joints')

    return LaunchDescription([
        declare_use_joint_state_publisher_gui_cmd,

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(package_share, 'launch', 'robochief_description.launch.py')),
            launch_arguments={'prefix': ''}.items()),

        Node(
            condition=IfCondition(use_joint_state_publisher_gui),
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            name='joint_state_publisher_gui',
            output='screen'),

        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', os.path.join(package_share, 'rviz', 'robochief.rviz')]),
    ])
