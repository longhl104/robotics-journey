# Static tf2: `base_link` to `laser_frame`

Notes from the Jazzy tutorials [Introducing tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Introduction-To-Tf2.html) and [Writing a static broadcaster (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Static-Broadcaster-Py.html), plus the run of `learning_tf2_py`.

## 1. What a frame is

A frame is a named coordinate system: an origin plus x, y, and z axes. Sensor readings and robot poses are numbers in some frame, so the name of that frame has to travel with the data.

tf2 stores how frames sit relative to each other. Here `base_link` is the robot body, and `laser_frame` is the laser scanner. The static transform says the scanner origin is 0.1 m forward and 0.2 m up from the body origin, with the same orientation.

## 2. What the four quaternion numbers mean for a zero rotation

A quaternion writes a 3D rotation as four numbers `(x, y, z, w)`. For a rotation of angle `θ` about a unit axis `(ax, ay, az)`:

- `x = ax * sin(θ/2)`
- `y = ay * sin(θ/2)`
- `z = az * sin(θ/2)`
- `w = cos(θ/2)`

A zero rotation has `θ = 0`, so `sin(0) = 0` and `cos(0) = 1`. The quaternion is therefore `(0, 0, 0, 1)`: no turn about any axis, and `laser_frame` keeps the same axis directions as `base_link`.

## 3. What `tf2_echo` printed

`ros2 run tf2_ros tf2_echo base_link laser_frame` reported the transform of `laser_frame` with respect to `base_link`:

```
At time 0.0
- Translation: [0.100, 0.000, 0.200]
- Rotation: in Quaternion (xyzw) [0.000, 0.000, 0.000, 1.000]
- Rotation: in RPY (radian) [0.000, -0.000, 0.000]
- Rotation: in RPY (degree) [0.000, -0.000, 0.000]
```

Translation matches `x = 0.1`, `y = 0.0`, `z = 0.2` metres. The quaternion is the identity rotation. `At time 0.0` is normal for a static transform on `/tf_static`.
