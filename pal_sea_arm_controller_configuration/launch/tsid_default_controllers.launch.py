# Copyright (c) 2026 PAL Robotics S.L. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from controller_manager.launch_utils import generate_load_controller_launch_description
from launch_pal.arg_utils import LaunchArgumentsBase, read_launch_argument
from launch_pal.param_utils import parse_parametric_yaml, merge_param_files
from launch_pal.robot_arguments import CommonArgs

from dataclasses import dataclass

# This rig has a single arm (joints arm_1_joint .. arm_7_joint, no left/right
# prefix) — unlike the dual-arm robots (Triago, Tiago Pro) this package's
# yaml files were adapted from, which is why ARM_SIDE_PREFIX is fixed to
# "arm" here rather than exposed as a "side" launch argument.
ARM_PREFIX = "arm"


@dataclass(frozen=True)
class LaunchArguments(LaunchArgumentsBase):
    use_sim_time: DeclareLaunchArgument = CommonArgs.use_sim_time
    namespace: DeclareLaunchArgument = CommonArgs.namespace


def declare_actions(
        launch_description: LaunchDescription, launch_args: LaunchArguments
):
    launch_description.add_action(OpaqueFunction(function=setup_controllers))
    return


def setup_controllers(context, *args, **kwargs):
    use_sim_time = read_launch_argument("use_sim_time", context)
    is_sim = use_sim_time == "True"
    remappings = {"ARM_SIDE_PREFIX": ARM_PREFIX}

    config_dir = os.path.join(
        get_package_share_directory("pal_sea_arm_controller_configuration"),
        "config", "tsid",
    )
    gains_dir = os.path.join(config_dir, "gains")

    controllers_to_spawn = [
        ("cartesian_space_controller_robot_frame", True),
    ]

    actions = []
    for base_name, spawn_inactive in controllers_to_spawn:
        controller_name = f"{ARM_PREFIX}_{base_name}"

        param_file = os.path.join(config_dir, f"{base_name}.yaml")
        parsed_yaml = parse_parametric_yaml(
            source_files=[param_file], param_rewrites=remappings)

        sim_postfix = "_sim" if is_sim else ""
        gains_file = os.path.join(gains_dir, f"{base_name}{sim_postfix}.yaml")
        if not os.path.isfile(gains_file):
            raise FileNotFoundError(
                f"TSID gains file not found for '{controller_name}' "
                f"({'sim' if is_sim else 'real robot'}): {gains_file}")
        print(f"[tsid_default_controllers] {controller_name}: "
              f"loading gains from {gains_file}")
        parsed_gains = parse_parametric_yaml(
            source_files=[gains_file], param_rewrites=remappings)
        parsed_yaml = merge_param_files([parsed_yaml, parsed_gains])

        extra_args = ["--inactive"] if spawn_inactive else []
        actions.append(generate_load_controller_launch_description(
            controller_name=controller_name,
            controller_params_file=parsed_yaml,
            extra_spawner_args=extra_args,
        ))

    return actions


def generate_launch_description():

    ld = LaunchDescription()

    launch_arguments = LaunchArguments()

    launch_arguments.add_to_launch_description(ld)

    declare_actions(ld, launch_arguments)

    return ld
