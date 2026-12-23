# tf2 time travel: follow `carrot1` 5 seconds late

Notes from [Time travel with tf2 (C++)](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Time-Travel-With-Tf2-Cpp.html) and from `turtle_tf2_time_travel_listener.py`.

## 1. What went wrong with the normal lookup 5 seconds in the past

For the first 5 seconds the buffer had no pose that old, so the lookup failed:

```
Could not transform turtle2 to carrot1: Lookup would require extrapolation into the past.  Requested time 1798057408.539667 but the earliest data is at time 1798057409.498136, when looking up transform from frame [carrot1] to frame [turtle2]
```

After history existed, `lookup_transform('turtle2', 'carrot1', when)` asked: where was `carrot1` 5 seconds ago, relative to `turtle2` 5 seconds ago? The listener then drove `turtle2` with that old relative pose, even though `turtle2` had already moved. After `turtle1` was driven, `turtle2` wandered to the wall at about `(11.089, 6.516)` and later `(7.740, 0.000)`, instead of trailing the carrot.

## 2. What the 6 arguments of `lookup_transform_full` mean

`lookup_transform_full('turtle2', now, 'carrot1', when, 'world', timeout)` asks a different question: where was `carrot1` 5 seconds ago, relative to `turtle2` now?

1. `turtle2`: target frame, the frame to express the result in
2. `now`: time at which `turtle2` is evaluated
3. `carrot1`: source frame, the pose being looked up
4. `when`: time at which `carrot1` is evaluated, 5 seconds in the past
5. `world`: fixed frame that does not move, used to carry the past carrot pose forward to now
6. `timeout`: wait up to 50 ms for the needed transforms

tf2 takes `carrot1` at `when` into `world`, then transforms from `world` into `turtle2` at `now`.

## 3. What `turtle2` did after the fix

After the first 5 seconds, `turtle2` sat on the spawn carrot at `(5.544, 7.544)`. `turtle1` then drove straight to the right, and the carrot moved with it. `turtle2` stayed on the old carrot for about 5 seconds, then followed the same line:

```
t=3.0  turtle1 (6.351, 5.544)  carrot now (6.299, 7.544)  turtle2 (5.544, 7.544)
t=7.0  turtle1 (9.576, 5.544)  carrot now (9.499, 7.544)  turtle2 (5.544, 7.544)
t=12.1 turtle1 (10.370, 5.544) carrot now (10.370, 7.544) turtle2 (8.039, 7.550)
```

`turtle2` was chasing the path `carrot1` had taken 5 seconds earlier, not the carrot's current pose.
