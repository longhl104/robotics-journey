# Planar arm kinematics

Notes from `scripts/planar_arm_kinematics.py`. Link lengths are `L1 = 0.30` m and `L2 = 0.20` m. The animation is saved to `docs/planar-arm.gif`. A matplotlib window opened in the Dev Container, so the same motion also played on screen.

## End positions and recovered angles

Pose 1, `q1 = 0`, `q2 = 0`:

```
forward end: (0.5, 0.0)
inverse angles: (0.0, 0.0)
```

Pose 2, `q1 = pi / 2`, `q2 = 0`:

```
forward end: (0.0, 0.5)
inverse angles: (1.5707963267948966, 0.0)
```

Pose 3, `q1 = 0`, `q2 = pi / 2`:

```
forward end: (0.3, 0.2)
inverse angles: (0.0, 1.5707963267948966)
```

Inverse demo target `(0.3, 0.2)` recovered `(0.0, 1.5707963267948966)`, and forward kinematics put the end back on that point.

## What the arm did between the poses

The arm started stretched along `+x`, swung smoothly up to `+y`, then folded the elbow so the end effector moved in to `(0.3, 0.2)`.
