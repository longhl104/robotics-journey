# tf2 lookups and time

Notes from [Learning about tf2 and time (C++)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Learning-About-Tf2-And-Time-Cpp.html) and from `turtle_tf2_listener.py` in the Python follow demo.

## 1. What time 0 means

`lookup_transform(..., rclpy.time.Time())` asks for time 0. In tf2 that means the latest transform already stored in the buffer, not the transform at the current clock time.

That call does not wait for a newer sample. The listener used whatever pose had already arrived, which was enough for `turtle2` to follow `turtle1`.

## 2. The error when asking for now with no timeout

The lookup was changed to `self.get_clock().now()` with no timeout. Each broadcaster stamps a transform, and that message takes a few milliseconds to reach the listener buffer. Asking for “now” immediately can request a time newer than the latest stored sample.

The launch then logged:

```
Could not transform turtle2 to turtle1: Lookup would require extrapolation into the future.  Requested time 1798001370.023664 but the latest data is at time 1798001370.013385, when looking up transform from frame [turtle1] to frame [turtle2]
```

`turtle2` stayed at the spawn pose `(4.000, 2.000)` while `turtle1` sat at `(5.544, 5.544)`.

## 3. What changed after the 50 ms timeout

The fourth argument `rclpy.duration.Duration(seconds=0.05)` lets `lookup_transform` wait up to 50 ms for the transform at that timestamp to arrive. After the rebuild, `turtle2` followed `turtle1` again: both ended near `(7.411, 6.391)` after `turtle1` was driven.

A few lookups still timed out and logged the same future-extrapolation message, then the next successful lookup continued the chase.
