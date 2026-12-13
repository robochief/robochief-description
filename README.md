# robochief_description

URDF/Xacro model of RoboChief, a holonomic robot with three omni wheels. Publishes the robot's TF tree via `robot_state_publisher`. Follows [REP 145](https://ros.org/reps/rep-0145.html) (mobile robot frames) and [REP 103](https://www.ros.org/reps/rep-0103.html#axis-orientation) (axis orientation).

![RoboChief, simulated](docs/robot.jpg)

## Package layout

```
urdf/robochief.xacro       # main file: all positions/dimensions as properties
urdf/parts/parts.xacro     # links and joints
urdf/functions/            # inertia macros
urdf/meshes/               # visual meshes (Wavefront OBJ)
launch/                    # robot_state_publisher / RViz launch files
rviz/                      # preconfigured RViz view
```

## Build

In a ROS 2 Humble workspace:

```bash
git clone https://github.com/robochief/robochief-description.git src/robochief-description
rosdep install --from-paths src --ignore-src -r -y
colcon build --packages-select robochief_description
source install/setup.bash
```

## Launch

TF tree only (for use on the robot):

```bash
ros2 launch robochief_description robochief_description.launch.py
```

With a namespace (also used as TF prefix):

```bash
ros2 launch robochief_description robochief_description.launch.py namespace:=robochief1
```

Local development view — RViz + joint state sliders:

```bash
ros2 launch robochief_description display.launch.py
```

### Launch Arguments (`robochief_description.launch.py`)

| Argument | Default | Description |
|----------|---------|-------------|
| `use_sim_time` | `false` | Use simulation (Gazebo) clock |
| `urdf_file` | `urdf/robochief.xacro` | Full path to the xacro/urdf file |
| `namespace` | `''` | Top-level namespace |
| `prefix` | `<namespace>/` | TF prefix |

## Check the model without ROS

```bash
xacro urdf/robochief.xacro > robochief.urdf
check_urdf robochief.urdf
```

## Replacing meshes

- Export each link as its own mesh, with its origin at the link origin (for a wheel, the centre of its axis).
- Use metres, or set `scale="0.001 0.001 0.001"` in the `<mesh>` tag for millimetres.
- Export at low or medium refinement; visualization does not need CAD precision.
- Put the files in `urdf/meshes/<part>/` and reference them in `urdf/parts/parts.xacro`.

## TF notes

- `robot_state_publisher` publishes all `fixed` joints on `/tf_static` and all movable joints on `/tf` (positions from `/joint_states`). No `static_transform_publisher` needed for anything that is part of the URDF.
- Movable joints (wheels) need a `/joint_states` source, otherwise their links are unresolved in RViz. For testing use `joint_state_publisher_gui` (included in `display.launch.py`).

## RoboChief repositories

| Repository | Contents |
|---|---|
| [robochief-ros2-control](https://github.com/robochief/robochief-ros2-control) | Hardware interface, drive controller and robot bringup |
| [robochief-description](https://github.com/robochief/robochief-description) | URDF and meshes |
| [robochief-gazebo](https://github.com/robochief/robochief-gazebo) | Gazebo Classic simulation |
| [robochief-nav2](https://github.com/robochief/robochief-nav2) | Nav2 bringup, docking, RViz panel |
| [robochief-nav2-plugins](https://github.com/robochief/robochief-nav2-plugins) | Nav2 controller, planner and costmap plugins |

Project page: [robochief.github.io](https://robochief.github.io)

## License

Copyright 2026 TU Dortmund University. Licensed under the [Apache License 2.0](LICENSE).
