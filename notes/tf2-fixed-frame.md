# Fixed tf2 frame: `carrot1` on `turtle1`

Notes from part 1 of the Jazzy tutorial [Adding a frame (Python)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Adding-A-Frame-Py.html) and from `fixed_frame_tf2_broadcaster.py`.

## 1. Why `carrot1` is a child of `turtle1`

`carrot1` is a goal defined in the turtle body frame: 2 m to the left of `turtle1`. Making it a child of `turtle1` keeps that offset in the local axes of the first turtle.

tf2 then chains `world` → `turtle1` → `carrot1`. When `turtle1` drives or turns, `carrot1` moves in `world` even though the `turtle1` → `carrot1` numbers stay `[0.0, 2.0, 0.0]`. With heading `1.122` rad, `turtle1` was at `(5.401, 7.258)` and `carrot1` in `world` was at `(3.599, 8.126)`.

## 2. Why this uses `TransformBroadcaster` even though the offset is fixed

The offset itself never changes, so a static broadcaster would describe the numbers. This node still uses `TransformBroadcaster` and republishes every 0.1 s on `/tf`.

`turtle1` is a moving parent. Each publication gets a fresh timestamp, so listeners look up `carrot1` at the current time while `turtle1` moves. `tf2_echo turtle1 carrot1` printed:

```
- Translation: [0.000, 2.000, 0.000]
- Rotation: in Quaternion (xyzw) [0.000, 0.000, 0.000, 1.000]
```

## 3. What `turtle2` did

On the previous demo, the listener `target_frame` was still `turtle1`. After `carrot1` appeared, `turtle2` stayed on top of `turtle1` at `(5.401, 7.258)`, 2 m from the carrot. Adding the frame did not change the follower.

`turtle_tf2_fixed_frame_demo.launch.py` sets `target_frame` to `carrot1`, so `turtle2` should chase the point 2 m to the left of `turtle1` instead of `turtle1` itself.
