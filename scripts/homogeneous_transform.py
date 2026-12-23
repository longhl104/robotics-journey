"""Yaw rotation, homogeneous transforms, inverse, and composition."""

import math
import subprocess
import sys

try:
    import numpy as np
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'numpy'])
    import numpy as np


def rotation_z(theta):
    """Return the 3x3 rotation matrix for a yaw of theta radians around z."""
    c = math.cos(theta)
    s = math.sin(theta)
    return np.array([
        [c, -s, 0.0],
        [s, c, 0.0],
        [0.0, 0.0, 1.0],
    ])


def homogeneous_transform(rotation, translation):
    """Build a 4x4 transform from a 3x3 rotation and translation (tx, ty, tz)."""
    transform = np.eye(4)
    transform[:3, :3] = rotation
    transform[:3, 3] = translation
    return transform


def invert_transform(transform):
    """Invert a rigid transform using R.T and -R.T @ t."""
    rotation = transform[:3, :3]
    translation = transform[:3, 3]
    inverse = np.eye(4)
    inverse[:3, :3] = rotation.T
    inverse[:3, 3] = -rotation.T @ translation
    return inverse


def transform_point(transform, point_xyz):
    """Apply a 4x4 transform to a 3D point written as a homogeneous column."""
    point_h = np.array([point_xyz[0], point_xyz[1], point_xyz[2], 1.0])
    return transform @ point_h


def format_xyz(point_h):
    """Format the xyz part of a homogeneous point."""
    return f'({point_h[0]}, {point_h[1]}, {point_h[2]})'


def main():
    yaw = math.pi / 2.0
    translation = (2.0, 3.0, 0.0)
    point = (1.0, 0.0, 0.0)

    rotation = rotation_z(yaw)
    t1 = homogeneous_transform(rotation, translation)
    transformed = transform_point(t1, point)

    print('Rotation matrix for yaw pi/2:')
    print(rotation)
    print()
    print('4x4 homogeneous transform T1:')
    print(t1)
    print()
    print('Transformed point (1, 0, 0):')
    print(format_xyz(transformed))
    print()

    t1_inv = invert_transform(t1)
    recovered = transform_point(t1_inv, transformed[:3])
    print('Inverse of T1:')
    print(t1_inv)
    print()
    print('Inverse applied to the transformed point:')
    print(format_xyz(recovered))
    print()

    t2 = homogeneous_transform(rotation_z(0.0), (1.0, 0.0, 0.0))
    t2_t1 = t2 @ t1
    t1_t2 = t1 @ t2
    point_t2_t1 = transform_point(t2_t1, point)
    point_t1_t2 = transform_point(t1_t2, point)

    print('T2 @ T1:')
    print(t2_t1)
    print('Point from T2 @ T1:')
    print(format_xyz(point_t2_t1))
    print()
    print('T1 @ T2:')
    print(t1_t2)
    print('Point from T1 @ T2:')
    print(format_xyz(point_t1_t2))
    print()
    print('Apply T1 first, then T2: T2 @ T1')


if __name__ == '__main__':
    main()
