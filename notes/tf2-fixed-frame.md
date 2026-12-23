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

With `target_frame` set to `carrot1`, `turtle2` followed the point 2 m to the left of `turtle1` and did not sit on `turtle1`.

At spawn, `turtle1` was at `(5.544, 5.544)` with heading `0`, so the carrot was at `(5.544, 7.544)`. `turtle2` drove to that carrot and stopped there: `turtle2` `(5.544, 7.544)`, 2.000 m from `turtle1` and 0.000 m from the carrot.

After `turtle1` was driven to `(7.810, 9.085)` with heading `1.997`, the carrot moved to `(5.988, 8.258)`. `turtle2` closed on the carrot:

```
turtle1 (7.810, 9.085)  turtle2 (6.009, 7.888)  carrot (5.989, 8.257)  d(t2,carrot)=0.369
turtle1 (7.810, 9.085)  turtle2 (5.991, 8.253)  carrot (5.988, 8.258)  d(t2,carrot)=0.005
```

The gap from `turtle2` to `turtle1` stayed about 2 m while `turtle2` tracked the moving carrot.
