# Homogeneous transforms

Notes from `scripts/homogeneous_transform.py`. Yaw is `pi / 2`, translation is `(2.0, 3.0, 0.0)`, and the input point is `(1.0, 0.0, 0.0)`.

## Printed matrices and points

Rotation matrix for yaw `pi / 2`:

```
[[ 6.123234e-17 -1.000000e+00  0.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00]]
```

4x4 homogeneous transform `T1`:

```
[[ 6.123234e-17 -1.000000e+00  0.000000e+00  2.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00  3.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00]]
```

Transformed point:

```
(2.0, 4.0, 0.0)
```

Inverse of `T1`:

```
[[ 6.123234e-17  1.000000e+00  0.000000e+00 -3.000000e+00]
 [-1.000000e+00  6.123234e-17  0.000000e+00  2.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00]]
```

Inverse applied to the transformed point:

```
(1.0, 0.0, 0.0)
```

`T2` uses yaw `0` and translation `(1.0, 0.0, 0.0)`.

`T2 @ T1`:

```
[[ 6.123234e-17 -1.000000e+00  0.000000e+00  3.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00  3.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00]]
```

Point from `T2 @ T1`: `(3.0, 4.0, 0.0)`

`T1 @ T2`:

```
[[ 6.123234e-17 -1.000000e+00  0.000000e+00  2.000000e+00]
 [ 1.000000e+00  6.123234e-17  0.000000e+00  4.000000e+00]
 [ 0.000000e+00  0.000000e+00  1.000000e+00  0.000000e+00]
 [ 0.000000e+00  0.000000e+00  0.000000e+00  1.000000e+00]]
```

Point from `T1 @ T2`: `(2.0, 5.0, 0.0)`

`T2 @ T1` matches "apply `T1` first, then `T2`". The point goes `(1, 0, 0)` → `(2, 4, 0)` → `(3, 4, 0)`. `T1 @ T2` applies `T2` first, so the point becomes `(2, 0, 0)` and then `(2, 5, 0)`.

## What the last row `[0, 0, 0, 1]` is for

A 3D point is written as `(x, y, z, 1)`. Multiplying by the 4x4 matrix uses the rotation and the translation, and the last row puts `1` back in the homogeneous slot. That keeps the result a point. A direction would use `0` in that slot, so the translation would not be added.

## How this 4x4 matrix relates to TF2 translation and quaternion

TF2 stores a transform as a translation `(x, y, z)` and a quaternion `(x, y, z, w)`. The 4x4 matrix is the same rigid motion in one array: the quaternion becomes the 3x3 rotation in the top-left, and the translation fills the last column. Applying that matrix to a homogeneous point is the same as rotating by the quaternion and then adding the translation.
