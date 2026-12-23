# Differential-drive kinematics

Notes from `scripts/diff_drive_kinematics.py`. Wheel radius is `0.05` m and wheel separation is `0.20` m. Both simulations start at pose `(0.0, 0.0, 0.0)`, use `dt = 0.1` s for `4.0` s, and take 40 steps. Matplotlib imported, so the two paths were saved to `docs/diff-drive-paths.png`.

## Printed wheel speeds

Forward, `wl = 2.0`, `wr = 2.0`:

```
v = 0.1 m/s, omega = 0.0 rad/s
```

Forward, `wl = 1.0`, `wr = 3.0`:

```
v = 0.1 m/s, omega = 0.5 rad/s
```

Inverse of that turning body speed:

```
wl = 1.0, wr = 3.0
```

## Final poses

Straight case, `wl = wr = 2.0`:

```
(0.4, 0.0, 0.0)
```

Turning case, `wl = 1.0`, `wr = 3.0`:

```
(0.18185948536513635, 0.2832293673094285, 2.0)
```

## What forward kinematics computes

Forward kinematics takes the left and right wheel speeds and computes the robot body motion: linear speed `v` and yaw rate `omega`. Equal wheel speeds drive straight. A faster right wheel turns the robot left.

## What inverse kinematics computes

Inverse kinematics takes a desired body motion `(v, omega)` and computes the left and right wheel speeds that produce it. Passing the turning result back through `inverse` recovered `wl = 1.0` and `wr = 3.0`.
