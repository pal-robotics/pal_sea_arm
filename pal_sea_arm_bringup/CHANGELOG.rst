^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
Changelog for package pal_sea_arm_bringup
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1.0.3 (2024-03-22)
------------------
* Merge branch 'dtk/fix/restructure' into 'humble-devel'
  Dtk/fix/restructure
  See merge request robots/pal_sea_arm!23
* update copyright year
* Restructure launch files pal-sea-arm-bringup
* Contributors: David ter Kuile, davidterkuile

2.10.4 (2026-12-17)
-------------------
* Allow play_motion2 motions with arm and gripper joints
  play_motion2 only plans the approach for a motion if one of
  motion_planner.planning_groups contains all of the motion's joints.
  The planner config only listed "arm", so motions including
  gripper_finger_joint failed with "No valid move groups found".
  Add a pal-pro-gripper planner config listing the arm, gripper and
  arm_gripper groups. The arm standalone play_motion2 launch now takes
  end_effector and loads motion_planner\_<end_effector>.yaml when it
  exists, falling back to motion_planner.yaml otherwise.
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
* Contributors: Luca Marchionni

2.10.3 (2026-11-27)
-------------------

2.10.2 (2026-11-18)
-------------------

2.10.1 (2026-11-17)
-------------------
* add boxing motion
* Contributors: susannamastromauro

2.10.0 (2026-11-13)
-------------------
* Automatic flake8
* Bump cmake_minimum_required to 3.10
* Contributors: Andrew Hoelscher

2.9.2 (2026-11-05)
------------------

2.9.1 (2026-10-30)
------------------
* add 'is_public_sim' bool to NOT start gravity compensation controller and 'input_state_broadcaster'
* Contributors: francescodorazio

2.9.0 (2026-10-26)
------------------
* change name motions
* add motions for sea calibration
* rm unused motion
* Contributors: silviamasiello, susannamastromauro

2.8.4 (2026-08-04)
------------------

2.8.3 (2026-07-30)
------------------

2.8.2 (2026-07-20)
------------------

2.8.1 (2026-07-06)
------------------

2.8.0 (2026-07-03)
------------------

2.7.0 (2026-07-02)
------------------

2.6.0 (2026-06-25)
------------------

2.5.1 (2026-06-17)
------------------

2.5.0 (2026-06-04)
------------------

2.4.1 (2026-05-29)
------------------

2.4.0 (2026-05-20)
------------------

2.3.1 (2026-05-12)
------------------

2.3.0 (2026-05-12)
------------------
* fix name launch-file
* Contributors: susannamastromauro

2.2.1 (2026-04-29)
------------------
* update motions
* remove module from CMakeList
* adding params for playmotion
* delete file yaml
* fix errors
* Contributors: susannamastromauro

2.2.0 (2026-04-28)
------------------

2.1.1 (2026-04-16)
------------------

2.1.0 (2026-04-15)
------------------
* Add arguments to support the new gazebo
* Contributors: thomas.peyrucain

2.0.1 (2026-04-10)
------------------
* fix typo
* Contributors: ileniaperrella

2.0.0 (2026-03-31)
------------------
* Add play_motion2 module
* delete import not used
* delete not necessary params
* fix path arm_standalone_motions.yaml
* fix playmotion2
* delete directory
* remove camera parameter
* remove tuck_arm node
* Delete unused imports in launch files
* update arm-standalone
* Contributors: Aina, susannamastromauro

1.25.0 (2026-03-18)
-------------------

1.24.0 (2026-02-18)
-------------------

1.23.2 (2026-02-10)
-------------------

1.23.1 (2026-02-03)
-------------------

1.23.0 (2026-02-02)
-------------------

1.22.1 (2026-01-08)
-------------------

1.22.0 (2025-12-05)
-------------------

1.21.0 (2025-10-29)
-------------------

1.20.2 (2025-10-29)
-------------------

1.20.1 (2025-10-27)
-------------------

1.20.0 (2025-10-23)
-------------------
* Add play_motion2 cli dependency
* Contributors: Isaac Acevedo

1.19.1 (2025-10-13)
-------------------

1.19.0 (2025-09-08)
-------------------
* fixed argument
* restored to original version
* changed world launch argument name
* Improved launch arguments
* reduced number of arguments
* Added mujoco tags
* Contributors: Ortisa Poci

1.18.7 (2025-08-01)
-------------------

1.18.6 (2025-07-29)
-------------------

1.18.5 (2025-07-28)
-------------------

1.18.4 (2025-07-28)
-------------------

1.18.3 (2025-07-23)
-------------------

1.18.2 (2025-06-17)
-------------------
* Added missing break statement
* Contributors: danielcostanzi

1.18.1 (2025-06-06)
-------------------

1.18.0 (2025-05-29)
-------------------

1.17.5 (2025-05-28)
-------------------

1.17.4 (2025-04-29)
-------------------

1.17.3 (2025-04-28)
-------------------
* fixed parsing of status code
* added option to calibrate all FTs
* Contributors: Daniel Costanzi

1.17.2 (2025-04-17)
-------------------

1.17.1 (2025-04-11)
-------------------

1.17.0 (2025-04-10)
-------------------

1.16.0 (2025-04-09)
-------------------

1.15.3 (2025-04-09)
-------------------
* added installation calibrate_ft_sensor
* edit - select slave from list
* script for calibrating the ft sensor
* Contributors: danielcostanzi

1.15.2 (2025-04-03)
-------------------

1.15.1 (2025-03-31)
-------------------

1.15.0 (2025-03-27)
-------------------
* Support in pal_sea_arm_bringup
* Contributors: oscarmartinez

1.14.5 (2025-02-28)
-------------------

1.14.4 (2025-02-19)
-------------------

1.14.3 (2025-02-05)
-------------------

1.14.2 (2025-01-23)
-------------------

1.14.1 (2025-01-21)
-------------------

1.14.0 (2025-01-16)
-------------------

1.13.0 (2024-11-07)
-------------------

1.12.0 (2024-10-29)
-------------------

1.11.6 (2024-10-21)
-------------------

1.11.5 (2024-10-09)
-------------------

1.11.4 (2024-10-08)
-------------------

1.11.3 (2024-10-02)
-------------------

1.11.2 (2024-09-30)
-------------------

1.11.1 (2024-09-27)
-------------------

1.11.0 (2024-09-19)
-------------------

1.10.1 (2024-09-09)
-------------------

1.10.0 (2024-08-06)
-------------------

1.0.9 (2024-07-11)
------------------

1.0.8 (2024-07-09)
------------------

1.0.7 (2024-06-26)
------------------
* Merge branch 'dtk/move-robot-args' into 'humble-devel'
  Change import for launch args
  See merge request robots/pal_sea_arm!30
* Create standalone robot args for sea arms
* Contributors: David ter Kuile, davidterkuile

1.0.6 (2024-05-22)
------------------

1.0.5 (2024-05-09)
------------------

1.0.4 (2024-04-26)
------------------
* 1.0.3
* Update Changelog
* update copyright year
* Restructure launch files pal-sea-arm-bringup
* Contributors: David ter Kuile

1.0.2 (2024-03-07)
------------------

1.0.1 (2024-01-29)
------------------

1.0.0 (2024-01-29)
------------------
* Merge branch 'fix-dep' into 'humble-devel'
  fix depend.
  See merge request robots/pal_sea_arm!18
* fix depend joint_trajectory_controller
* Merge branch 'ros2-migration' into 'humble-devel'
  Ros2 migration
  See merge request robots/pal_sea_arm!17
* delete configs file that are already defined in the TIAGo PRO pkgs
* add jtc jsb exec_depend
* clean the yaml file for play_motion2 deleting ft_sensor param
* fix typo
* delete the ft_sensor param in the joyteleop bc not necessary
* uncomment the gripper in the joytelop config files
* update to 3.8 the cmake_minimum_required Version
* clean default controller + playmotion2 added
* update motions files
* add launch files foor bringup
* fix motion file indentation
* enable regen_em_file to generate the configs file in the bringup
* migration of CMakeLists.txt and package.xml to ros2
* Contributors: Adria Roig, ileniaperrella

0.1.3 (2023-10-27)
------------------

0.1.2 (2023-10-24)
------------------

0.1.1 (2023-10-23)
------------------

0.1.0 (2023-10-20)
------------------
* Merge branch 'new_name' into 'master'
  Change tiago_pro_arm ro pal_sea_arm and combine both urdf
  See merge request robots/pal_sea_arm!9
* Address comments + fix colors
* Change tiago_pro_arm ro pal_sea_arm and combine both urdf
* Contributors: Jordan Palacios, thomaspeyrucain
