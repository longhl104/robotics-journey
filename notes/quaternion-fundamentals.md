# Quaternion fundamentals

Notes from the Jazzy tutorial [Quaternion fundamentals](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Quaternion-Fundamentals.html) and from `learning_tf2_py/quaternion_fundamentals.py`. SciPy imported, so conversions and products used `scipy.spatial.transform.Rotation`. Every quaternion below is in ROS 2 order `(x, y, z, w)`.

## Printed values

Identity rotation, roll = 0, pitch = 0, yaw = 0:

```
(0.0, 0.0, 0.0, 1.0)
```

Yaw of 90 degrees (`1.57079632679` rad):

```
(0.0, 0.0, 0.7071067811848163, 0.7071067811882787)
z = sin(theta / 2) = 0.7071067811848163
w = cos(theta / 2) = 0.7071067811882787
```

Tutorial example, roll = `1.5707`, pitch = `0`, yaw = `-1.5707`:

```
(0.49999999768028713, -0.49995183660262615, -0.49999999768028713, 0.5000481633973738)
```

Magnitudes `sqrt(x*x + y*y + z*z + w*w)`:

```
identity: 1.0
yaw 90 deg: 1.0
tutorial example: 0.9999999999999999
```

Identity multiplied by a 180 degree rotation about X, roll = `3.14159`, then inverted by negating `x`, `y`, and `z`:

```
product:  (0.9999999999991198, 0.0, 0.0, 1.3267948966775328e-06)
inverted: (-0.9999999999991198, -0.0, -0.0, 1.3267948966775328e-06)
```

Relative rotation, `q2` (yaw = 90 deg) times the inverse of `q1` (yaw = 0):

```
(0.0, 0.0, 0.7071067811848163, 0.7071067811882787)
matches the 90 degree yaw quaternion: True
```

## Why `w` is last in ROS 2

ROS 2 stores a quaternion as `(x, y, z, w)` so the vector part lines up with the `x`, `y`, and `z` axes, and the scalar `w` sits at the end. `geometry_msgs/msg/Quaternion` uses that same field order. Some libraries, such as Eigen, put `w` first, so a conversion has to keep the ROS 2 order when filling a message.

## Why multiplication order matters

Quaternion multiplication is not commutative: `q_a * q_b` and `q_b * q_a` generally describe different orientations. The product applies the right-hand rotation first, then the left-hand rotation. Swapping the factors reverses that sequence, so a composed pose or a relative rotation can come out wrong.

## What inverting a quaternion does

For a unit quaternion, the inverse is the conjugate: negate `x`, `y`, and `z`, and leave `w` unchanged. That undoes the original rotation. Multiplying an orientation by the inverse of another recovers the relative turn from the second orientation to the first, which is how `q2 * inverse(q1)` recovered the 90 degree yaw.
