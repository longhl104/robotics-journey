# Dynamic tf2 frame: moving `carrot1`

Notes from part 2 of the Jazzy tutorial [Adding a frame (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Py.html) and from `ros2 launch learning_tf2_py turtle_tf2_dynamic_frame_demo.launch.py`.

## 1. How the moving carrot differs from the fixed carrot

The fixed broadcaster always published `turtle1` → `carrot1` as translation `[0.000, 2.000, 0.000]`. The carrot stayed 2 m to the left of `turtle1` in the turtle frame.

The dynamic broadcaster still uses `turtle1` as the parent, but every 0.1 s it recomputes the offset from the clock: `x = seconds * π`, then `translation.x = 10 * sin(x)` and `translation.y = 10 * cos(x)`. The listener still targets `carrot1`, so `turtle2` chases that moving point. Only one carrot broadcaster runs in this launch.

## 2. What the radius 10 circle means

`10 * sin` and `10 * cos` put `carrot1` on a circle of radius 10 m around `turtle1`. The turtlesim window is only about 11 m across, so that circle is larger than the window and `carrot1` often lies outside the walls.

Because the tutorial uses the integer clock second, the angle jumps by `π` each second. `sin(nπ) = 0` and `cos(nπ) = ±1`, so the published offset flipped between `[0.000, 10.000, 0.000]` and `[0.000, -10.000, 0.000]`. Each flip sent the carrot to the opposite side of `turtle1`.

## 3. What `turtle2` did

`turtle2` chased the moving carrot and kept hitting the walls, because the goal was often outside the window.

`ros2 run tf2_ros tf2_echo turtle1 carrot1` printed a changing translation. One sample:

```
At time 1798001089.357213844
- Translation: [0.000, -10.000, 0.000]
- Rotation: in Quaternion (xyzw) [0.000, 0.000, 0.000, 1.000]
```

The next second the translation was `[0.000, 10.000, 0.000]`. Meanwhile `turtle2` moved from about `(6.776, 3.057)` toward the carrot, then later sat near the top wall at `(6.391, 11.089)` while the carrot was outside at `(-3.714, 4.627)`.
