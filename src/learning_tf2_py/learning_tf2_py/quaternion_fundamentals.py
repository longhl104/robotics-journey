"""Print quaternion conversions, products, inversion, and relative rotation."""

import math

try:
    from scipy.spatial.transform import Rotation
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


def quaternion_from_euler(roll, pitch, yaw):
    """Convert fixed-frame roll, pitch, and yaw in radians to (x, y, z, w)."""
    if HAS_SCIPY:
        return tuple(
            float(v) for v in Rotation.from_euler(
                'xyz', [roll, pitch, yaw]).as_quat())

    half_roll = roll * 0.5
    half_pitch = pitch * 0.5
    half_yaw = yaw * 0.5
    cr = math.cos(half_roll)
    sr = math.sin(half_roll)
    cp = math.cos(half_pitch)
    sp = math.sin(half_pitch)
    cy = math.cos(half_yaw)
    sy = math.sin(half_yaw)
    x = sr * cp * cy - cr * sp * sy
    y = cr * sp * cy + sr * cp * sy
    z = cr * cp * sy - sr * sp * cy
    w = cr * cp * cy + sr * sp * sy
    return (x, y, z, w)


def quaternion_multiply(q_left, q_right):
    """Return q_left * q_right in (x, y, z, w) order."""
    if HAS_SCIPY:
        product = Rotation.from_quat(q_left) * Rotation.from_quat(q_right)
        return tuple(float(v) for v in product.as_quat())

    x0, y0, z0, w0 = q_left
    x1, y1, z1, w1 = q_right
    x = w0 * x1 + x0 * w1 + y0 * z1 - z0 * y1
    y = w0 * y1 - x0 * z1 + y0 * w1 + z0 * x1
    z = w0 * z1 + x0 * y1 - y0 * x1 + z0 * w1
    w = w0 * w1 - x0 * x1 - y0 * y1 - z0 * z1
    return (x, y, z, w)


def invert_quaternion(q):
    """Invert a unit quaternion by negating x, y, and z and keeping w."""
    x, y, z, w = q
    return (-x, -y, -z, w)


def quaternion_magnitude(q):
    """Return sqrt(x*x + y*y + z*z + w*w)."""
    x, y, z, w = q
    return math.sqrt(x * x + y * y + z * z + w * w)


def format_quaternion(q):
    """Format a quaternion as (x, y, z, w)."""
    x, y, z, w = q
    return f'({x}, {y}, {z}, {w})'


def quaternions_match(q_a, q_b, tol=1e-9):
    """Return True if two quaternions represent the same rotation."""
    same = all(abs(a - b) <= tol for a, b in zip(q_a, q_b))
    opposite = all(abs(a + b) <= tol for a, b in zip(q_a, q_b))
    return same or opposite


def main():
    """Run the quaternion fundamentals examples and print each result."""
    if HAS_SCIPY:
        backend = 'scipy.spatial.transform.Rotation'
    else:
        backend = 'math fallback'
    print(f'Using {backend}. Printed quaternions are (x, y, z, w).')
    print()

    q_identity = quaternion_from_euler(0.0, 0.0, 0.0)
    print('1. Identity rotation, roll = 0, pitch = 0, yaw = 0:')
    print(f'   {format_quaternion(q_identity)}')
    print()

    yaw_90 = 1.57079632679
    q_yaw_90 = quaternion_from_euler(0.0, 0.0, yaw_90)
    z_half = math.sin(yaw_90 / 2.0)
    w_half = math.cos(yaw_90 / 2.0)
    print('2. Yaw of 90 degrees (1.57079632679 rad):')
    print(f'   {format_quaternion(q_yaw_90)}')
    print(f'   z = sin(theta / 2) = {z_half}')
    print(f'   w = cos(theta / 2) = {w_half}')
    print()

    q_tutorial = quaternion_from_euler(1.5707, 0.0, -1.5707)
    print('3. Tutorial example, roll = 1.5707, pitch = 0, yaw = -1.5707:')
    print(f'   {format_quaternion(q_tutorial)}')
    print()

    print('4. Quaternion magnitudes:')
    for label, q in (
        ('identity', q_identity),
        ('yaw 90 deg', q_yaw_90),
        ('tutorial example', q_tutorial),
    ):
        print(f'   {label}: {quaternion_magnitude(q)}')
    print()

    q_roll_180 = quaternion_from_euler(3.14159, 0.0, 0.0)
    q_product = quaternion_multiply(q_roll_180, q_identity)
    q_inverted = invert_quaternion(q_product)
    print(
        'Multiply identity by a 180 degree rotation about X '
        '(roll = 3.14159):')
    print(f'   product:  {format_quaternion(q_product)}')
    print(f'   inverted: {format_quaternion(q_inverted)}')
    print()

    q1 = quaternion_from_euler(0.0, 0.0, 0.0)
    q2 = quaternion_from_euler(0.0, 0.0, yaw_90)
    q_relative = quaternion_multiply(q2, invert_quaternion(q1))
    matches = quaternions_match(q_relative, q_yaw_90)
    print('Relative rotation, q2 (yaw = 90 deg) * inverse(q1) (yaw = 0):')
    print(f'   {format_quaternion(q_relative)}')
    print(f'   matches the 90 degree yaw quaternion: {matches}')


if __name__ == '__main__':
    main()
