# schunk_gripper_description

ROS 2 description package for Schunk grippers and fingers. The package contains
URDF/Xacro descriptions, meshes, a shared RViz configuration, and launch files
for previewing the models.

## Supported gripper descriptions

| Launch value | Description file | Root link | Movable joints |
| --- | --- | --- | --- |
| `egp64` | `urdf/egp64_gripper.urdf` | `egp64_base_link` | `egp64_joint` |
| `egu50` | `urdf/egu_50_gripper.xacro` | `egu50_housing` | `egu50_joint` |
| `egu50_jaws` | `urdf/egu_50_gripper_jaws.xacro` | `egu50_base_link` | `egu50_joint` |
| `ezu30` | `urdf/ezu_30_gripper.xacro` | `ezu_gba_30_housing` | `sliding_mate_1`, `sliding_mate_2`, `sliding_mate_3` |

The `egp64`, `egu50`, `egu50_jaws`, and `ezu30` descriptions use mimic joints,
so moving the primary joint in `joint_state_publisher_gui` also moves the
linked fingers, sliders, or jaw.

## Build

```sh
colcon build --symlink-install --packages-select schunk_gripper_description
source install/setup.bash
```

Run these commands from the root of the ROS 2 workspace, not from this package
directory.

## Preview in RViz

The RViz launch starts:

- `joint_state_publisher_gui` for moving the gripper joints.
- `robot_state_publisher` for publishing the selected robot description.
- A static transform from `world` to the selected gripper root link.
- `rviz2` with the package RViz configuration.

The default preview is the EGP64 gripper with fingers:

```sh
ros2 launch schunk_gripper_description display.launch.py
```

Use the `gripper` launch argument to preview the other gripper descriptions:

```sh
ros2 launch schunk_gripper_description display.launch.py gripper:=egp64
ros2 launch schunk_gripper_description display.launch.py gripper:=egu50
ros2 launch schunk_gripper_description display.launch.py gripper:=egu50_jaws
ros2 launch schunk_gripper_description display.launch.py gripper:=ezu30
```

In RViz, use the left display panel to switch the robot model between visual and
collision geometry. Use the joint slider window to open and close the gripper.

## Preview in Gazebo

The Gazebo launch uses the same `gripper` launch argument as the RViz preview.
The default model is the standalone EGP64 description:

```sh
ros2 launch schunk_gripper_description gazebo.launch.py
```

For example, spawn the EGU-50 with gripper jaws with:

```sh
ros2 launch schunk_gripper_description gazebo.launch.py gripper:=egu50_jaws
```

## Reuse as a Xacro macro

`urdf/egp64_gripper_macro.xacro` provides a reusable macro for mounting
the EGP64 gripper on another robot model:

```xml
<xacro:include filename="$(find-pkg-share schunk_gripper_description)/urdf/egp64_gripper_macro.xacro" />

<xacro:schunk-egp64-with-fingers parent_link="tool0" prefix="gripper_">
  <origin xyz="0 0 0" rpy="0 0 0" />
</xacro:schunk-egp64-with-fingers>
```

The macro creates a fixed joint from `parent_link` to the gripper base and
prefixes generated links and joints when `prefix` is set.

`urdf/egu_50_gripper_jaws_macro.xacro` exposes `xacro:egu-50-jaws` for reuse
from another robot description, while `urdf/egu_50_gripper_jaws.xacro` remains
the standalone preview / spawn entrypoint.

## Preview rviz with joints

![RVIZ Display](doc/rviz_display.PNG)

## Preview collisions (box)

![RVIZ Display](doc/rviz_collision.PNG)
