# Stamped points and tf2: `turtle3` in the `turtle1` frame

Notes from the Jazzy tutorial [Using stamped datatypes with tf2 MessageFilter](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Using-Stamped-Datatypes-With-Tf2-Ros-MessageFilter.html), from `ros2 launch learning_tf2_py turtle_tf2_sensor_message_launch.py`, and from `turtle_tf2_point_listener.py`.

## 1. The raw `PointStamped` in `world`

`turtle_tf2_message_broadcaster` spawned `turtle3` at `(4.0, 2.0)` and drove it in a circle with `linear.x = 1.0` and `angular.z = 1.0`. Each pose became a `PointStamped` on `/turtle3/turtle_point_stamped` with `frame_id` `world`. One echo was:

```
header:
  stamp:
    sec: 1798059260
    nanosec: 146378961
  frame_id: world
point:
  x: 4.964209079742432
  y: 2.7658183574676514
  z: 0.0
```

Those `x` and `y` values are `turtle3`'s position in `world`. The launch showed `turtle1` at the spawn pose and `turtle3` drawing a circular trail.

## 2. Why the official node uses `MessageFilter`, and what the timeout lookup does

The official C++ node wraps the `PointStamped` subscription in `tf2_ros::MessageFilter`. The filter holds each stamped message until `canTransform` into `turtle1` succeeds, then calls the callback. That avoids dropping a sensor sample just because the matching transform has not arrived yet.

This Python listener subscribes directly. For each message it looks up `turtle1` from `msg.header.frame_id` at the message stamp, waits up to 50 ms, then calls `do_transform_point`. `MultiThreadedExecutor` lets the transform listener keep filling the buffer while that timeout waits. If the lookup still fails, the sample is logged and skipped. The timeout is a short wait on the current message. `MessageFilter` queues messages and delivers them later when the transform is ready.

## 3. The 2 transformed points

With `turtle1` still at `(5.544, 5.544)`, two logs a few seconds apart were:

```
[INFO] [1798059333.551620259] [turtle_tf2_point_listener]: turtle3 in turtle1 frame: x=-2.3331496715545654 y=-3.1693835258483887 z=0.0
[INFO] [1798059337.571975362] [turtle_tf2_point_listener]: turtle3 in turtle1 frame: x=-1.563072681427002 y=-1.5445122718811035 z=0.0
```

Those coordinates already change because `turtle3` is circling. After `turtle1` was driven to about `(9.374, 8.444)`, `turtle3` kept circling at `linear.x = 1.0`, `angular.z = 1.0`, and the same point jumped in the `turtle1` frame:

```
[INFO] [1798059423.751320115] [turtle_tf2_point_listener]: turtle3 in turtle1 frame: x=-6.602092639462732 y=2.2267818457126687 z=0.0
```

The published `world` point stayed on `turtle3`'s circle. The logged `turtle1` coordinates moved because the target frame itself had moved.
