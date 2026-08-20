# robochief_description

URDF/Xacro description package for the Robochief robot. Publishes the robot's TF tree via `robot_state_publisher`. Follows [REP 145](https://ros.org/reps/rep-0145.html) (mobile robot frames) and [REP 103](https://www.ros.org/reps/rep-0103.html#axis-orientation) (axis orientation).

Structure is based on `ros_robomaster_description`:

```
urdf/robochief.xacro       # main file: all positions/dimensions as properties
urdf/parts/parts.xacro     # links and joints
urdf/functions/            # inertia macros
urdf/meshes/               # visual meshes (exported from Fusion 360)
launch/                    # robot_state_publisher / RViz launch files
rviz/                      # preconfigured RViz view
```

## Build

Inside a ROS 2 Humble workspace:

```bash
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

## Meshes from Fusion 360

Workflow for adding visual meshes:

1. Export each *link* as its own mesh (body, each wheel type once, sensors) — not the whole assembly.
2. Place the mesh origin where the link origin should be (e.g. wheel center on the rotation axis), otherwise offsets have to be compensated in the URDF.
3. Format: STL is the simplest export from Fusion 360 (no colors/textures, set material in URDF). For colored/textured models export OBJ and convert to Collada (`.dae`) in Blender.
4. Units: ROS expects meters. If the export is in mm, use `scale="0.001 0.001 0.001"` in the `<mesh>` tag.
5. Reduce mesh resolution on export (refinement: low/medium) — RViz does not need CAD precision.

Meshes go into `urdf/meshes/<part>/` and are referenced like:

```xml
<mesh filename="file://$(find robochief_description)/urdf/meshes/base/Base.stl" scale="0.001 0.001 0.001" />
```

## TF notes

- `robot_state_publisher` publishes all `fixed` joints on `/tf_static` and all movable joints on `/tf` (positions from `/joint_states`). No `static_transform_publisher` needed for anything that is part of the URDF.
- Movable joints (wheels) need a `/joint_states` source, otherwise their links are unresolved in RViz. For testing use `joint_state_publisher_gui` (included in `display.launch.py`).
