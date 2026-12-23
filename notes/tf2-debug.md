# Debugging tf2: missing frame, then a timestamp that was too new

Notes from [Debugging tf2](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Debugging-Tf2-Problems.html) and from `turtle_tf2_listener_debug.py`.

## 1. The missing `turtle3` frame and what `view_frames` showed

The debug listener first asked for `lookup_transform('turtle3', 'turtle1', now)` with no timeout. `turtle2` stayed at `(4.000, 2.000)` while `turtle1` was driven. The listener logged:

```
Could not transform turtle2 to turtle1: "turtle3" passed to lookupTransform argument target_frame does not exist.
```

`tf2_echo turtle3 turtle1` reported the same missing frame. `view_frames` wrote `frames_2026-12-23_20.33.25.pdf` rather than `frames.pdf`. The graph had three frames: `world`, `turtle1`, and `turtle2`. Both turtles were children of `world` at about 62.7 Hz. `turtle3` was not in the tree.

## 2. The timestamp error and the `tf2_monitor` delay

After `'turtle3'` was changed back to `'turtle2'`, the lookup still used `now` with no timeout. The frames existed, but the requested time was newer than the latest stored transform:

```
Could not transform turtle2 to turtle1: Lookup would require extrapolation into the future.  Requested time 1798058062.370273 but the latest data is at time 1798058062.356430, when looking up transform from frame [turtle1] to frame [turtle2]
```

`turtle2` still stayed at `(4.000, 2.000)`.

`ros2 run tf2_ros tf2_monitor turtle2 turtle1` reported:

```
RESULTS: for turtle2 to turtle1
Chain is: turtle1
Net delay     avg = 0.00162643: max = 0.0163631
```

The average net delay was about 1.6 ms. Asking for the transform 100 ms ago then let `turtle2` follow: after `turtle1` stopped at `(8.796, 5.544)`, `turtle2` closed from about 1.54 m to 0.033 m.

## 3. The final lookup that made `turtle2` follow

The 100 ms lookback was only a check. The real fix was the 50 ms timeout:

```python
lookup_transform('turtle2', self.target_frame, self.get_clock().now(), rclpy.duration.Duration(seconds=0.05))
```

That wait is longer than the measured ~1.6 ms delay, so the lookup can pick up the sample stamped near `now`. After the rebuild, `turtle2` followed again: it started near `(5.544, 5.544)`, chased `turtle1` as it drove to `(8.796, 5.544)`, and the gap closed from 1.542 m to 0.101 m.
