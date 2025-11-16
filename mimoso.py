# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Configuration for Agility robots.

The following configurations are available:

* :obj:`CASSIE_CFG`: Agility Cassie robot with simple PD controller for the legs

Reference: https://github.com/UMich-BipedLab/Cassie_Model/blob/master/urdf/cassie.urdf
"""

import isaaclab.sim as sim_utils
from isaaclab.actuators import ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg
from isaaclab.utils.assets import ISAACLAB_NUCLEUS_DIR

##
# Configuration
##


MIMOSO_CFG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        usd_path=f"/home/castanheira/mimo_ws/IsaacLab/source/isaaclab_tasks/isaaclab_tasks/manager_based/locomotion/velocity/config/mimoso_humanoid/new_mimo.usd",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=False, solver_position_iteration_count=4, solver_velocity_iteration_count=4
        ),
    ),
    # init_state=ArticulationCfg.InitialStateCfg(
    #     pos=(0.0, 0.0, 0.252),
    #     joint_pos={
    #         ".*_hip_yaw": 0.0,
    #         "left_hip_roll":  -0.12,
    #         "right_hip_roll": 0.12,
    #         ".*_hip_pitch": -0.34,
    #         ".*_knee": 0.785,
    #         ".*_ankle": -0.436,
    #         "right_feet": -0.12,
    #         "left_feet": 0.12,
    #         "torso_roll_joint": 0.0,
    #         "torso_pitch_joint": 0.0,
    #     },
    #     joint_vel={".*": 0.0},
    #     ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 0.252),
        joint_pos={
            ".*_hip_yaw": 0.0,
            ".*_hip_roll": 0.0,
            ".*_hip_pitch": -0.34,
            ".*_knee": 0.785,
            ".*_ankle": -0.436,
            ".*_feet": 0.0,
            "torso_roll_joint": 0.0,
            "torso_pitch_joint": 0.0,
        },
        joint_vel={".*": 0.0},
        ),
    soft_joint_pos_limit_factor=0.9,
    actuators={
        "hip": ImplicitActuatorCfg(
            joint_names_expr=[".*_hip_yaw",".*_hip_roll",".*_ankle", ".*_feet"],
            effort_limit= 10,
            velocity_limit= 0.1,
            stiffness={
                ".*_hip_yaw": 50,
                ".*_hip_roll": 50,
                ".*_ankle": 50,
                ".*_feet": 50,
            },
            damping={
                ".*_hip_yaw": 5,
                ".*_hip_roll": 5,
                ".*_ankle": 5,
                ".*_feet": 5,
            },
        ),
        "knee": ImplicitActuatorCfg(
            joint_names_expr=[".*_knee"],
            effort_limit=  10,
            velocity_limit= 0.1,
            stiffness={
                 ".*_knee": 50,
            },
            damping={
                 ".*_knee": 5,
            },
        ),
        "legs": ImplicitActuatorCfg(
            joint_names_expr=[".*_hip_pitch"],
            effort_limit= 10,
            velocity_limit= 0.1,
            stiffness={
                ".*_hip_pitch": 50,
            },
            damping={
                ".*_hip_pitch": 5,
            },
        ),
        "body": ImplicitActuatorCfg(
            joint_names_expr=["torso_roll_joint", "torso_pitch_joint"],
            effort_limit=  10,
            velocity_limit= 0.1, 
            stiffness= 50,
            damping= 5,
        ),

    },
)
