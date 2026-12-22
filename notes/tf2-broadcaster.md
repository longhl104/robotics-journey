# Dynamic tf2: `world` to `turtle1`

Notes from the Jazzy tutorial [Writing a broadcaster (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Broadcaster-Py.html) and from `learning_tf2_py/dynamic_tf2_broadcaster.py`.

## 1. How this differs from the static broadcaster

The static broadcaster sent one transform from `base_link` to `laser_frame` once at startup on `/tf_static`. That pose stayed fixed.

This node uses `TransformBroadcaster` and publishes `world` to `turtle1` on `/tf` every time `/turtle1/pose` arrives. Translation comes from the turtle `x` and `y`, and the rotation follows the heading `theta`, so the transform updates while the turtle moves.

## 2. How `theta` became `z` and `w`

Turtlesim heading is a yaw angle about the vertical axis. A rotation of `theta` radians around `z` is the quaternion:

- `x = 0`
- `y = 0`
- `z = sin(theta / 2)`
- `w = cos(theta / 2)`

The half-angle comes from the quaternion formula for a rotation about a unit axis. At spawn, `theta = 0`, so `z = 0` and `w = 1`. As the turtle turned, `z` and `w` changed together and stayed a unit quaternion.

## 3. One `tf2_echo` sample while the turtle was moving

`ros2 run tf2_ros tf2_echo world turtle1` printed this sample after the turtle had left the spawn pose:

```
At time 1797979788.702682977
- Translation: [6.056, 5.659, 0.000]
- Rotation: in Quaternion (xyzw) [0.000, 0.000, 0.210, 0.978]
- Rotation: in RPY (radian) [0.000, -0.000, 0.422]
- Rotation: in RPY (degree) [0.000, -0.000, 24.202]
```

Spawn translation was `[5.544, 5.544, 0.000]` with quaternion `[0.000, 0.000, 0.000, 1.000]`. Later samples reached `[6.779, 6.883, 0.000]` with quaternion `[0.000, 0.000, 0.728, 0.685]`, so both translation and rotation changed while the turtle moved.
