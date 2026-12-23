# tf2 listener: `turtle2` follows `turtle1`

Notes from the Jazzy tutorial [Writing a listener (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Writing-A-Tf2-Listener-Py.html) and from `ros2 launch learning_tf2_py turtle_tf2_demo.launch.py`.

## 1. What `lookup_transform` from `turtle2` to `turtle1` returns

The listener calls `lookup_transform('turtle2', 'turtle1', Time())`. That returns the pose of `turtle1` expressed in the `turtle2` frame.

The translation is where `turtle1` sits relative to `turtle2`: `x` is forward/back in `turtle2`, `y` is left/right. The rotation is the heading difference between the two turtles. When `turtle1` was ahead and to the right of `turtle2`, one sample was:

```
- Translation: [0.308, -0.107, 0.000]
- Rotation: in Quaternion (xyzw) [0.000, 0.000, -0.129, 0.992]
```

The listener turns that offset into velocity: `angular.z = atan2(y, x)` and `linear.x = 0.5 * sqrt(x^2 + y^2)`. When the two turtles overlap, the translation is about `[0.000, 0.000, 0.000]`, so the commanded speed drops toward zero.

## 2. Why the broadcaster needed the `turtlename` parameter

The earlier broadcaster was fixed to `/turtle1/pose` and `child_frame_id = turtle1`. The follow demo needs both `turtle1` and `turtle2` in the tf tree, so the same node has to run twice with different names.

The `turtlename` parameter, default `turtle1`, chooses the pose topic `/{turtlename}/pose` and the child frame. The launch file starts one broadcaster with `turtle1` and one with `turtle2`. The listener can then look up `turtle2` → `turtle1`.

## 3. What I saw when `turtle2` followed `turtle1`

The launch spawned `turtle1` near `(5.544, 5.544)` and `turtle2` at `(4.000, 2.000)`. `turtle2` drove toward `turtle1` and caught up.

After `turtle1` was driven away, the gap grew, then closed once `turtle1` stopped:

```
t  turtle1_xy       turtle2_xy       dist
2.2  (5.093, 9.268)  (6.159, 9.143)  1.073
4.2  (3.554, 7.844)  (4.798, 9.120)  1.782
6.2  (3.554, 7.844)  (3.772, 8.293)  0.499
9.3  (3.554, 7.844)  (3.575, 7.902)  0.062
```

`turtle2` kept moving toward the latest `turtle1` pose until the two turtles were almost on top of each other.
