"""Differential-drive forward and inverse kinematics, plus pose simulation."""

import math
from pathlib import Path

WHEEL_RADIUS = 0.05
WHEEL_SEPARATION = 0.20
POSE_EPS = 1e-12


def forward(wl, wr):
    """Return body speed (v, omega) from left and right wheel speeds."""
    v = WHEEL_RADIUS * (wr + wl) / 2.0
    omega = WHEEL_RADIUS * (wr - wl) / WHEEL_SEPARATION
    return (v, omega)


def inverse(v, omega):
    """Return wheel speeds (wl, wr) from body speed (v, omega)."""
    half_turn = (omega * WHEEL_SEPARATION) / (2.0 * WHEEL_RADIUS)
    wl = (v / WHEEL_RADIUS) - half_turn
    wr = (v / WHEEL_RADIUS) + half_turn
    return (wl, wr)


def pose_after(v, omega, t, start=(0.0, 0.0, 0.0)):
    """Return the unicycle pose after t seconds of constant (v, omega)."""
    x0, y0, theta0 = start
    theta = theta0 + omega * t
    if abs(omega) < POSE_EPS:
        x = x0 + v * math.cos(theta0) * t
        y = y0 + v * math.sin(theta0) * t
        return (x, y, theta)

    radius = v / omega
    x = x0 + radius * (math.sin(theta) - math.sin(theta0))
    y = y0 + radius * (math.cos(theta0) - math.cos(theta))
    return (x, y, theta)


def simulate(v, omega, dt, duration, start=(0.0, 0.0, 0.0)):
    """Sample the pose every dt seconds for duration. Return the path."""
    steps = int(round(duration / dt))
    path = []
    for step in range(steps + 1):
        path.append(pose_after(v, omega, step * dt, start))
    return path


def format_pose(pose):
    """Format a pose as (x, y, theta)."""
    x, y, theta = pose
    return f'({x}, {y}, {theta})'


def save_paths(straight_path, turning_path, output_path):
    """Save both simulated paths. Return True if matplotlib wrote the figure."""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError:
        return False

    fig, ax = plt.subplots()
    ax.plot(
        [pose[0] for pose in straight_path],
        [pose[1] for pose in straight_path],
        label='straight: wl = wr = 2.0',
    )
    ax.plot(
        [pose[0] for pose in turning_path],
        [pose[1] for pose in turning_path],
        label='turning: wl = 1.0, wr = 3.0',
    )
    ax.set_aspect('equal', adjustable='box')
    ax.set_xlabel('x (m)')
    ax.set_ylabel('y (m)')
    ax.set_title('Differential-drive paths from (0, 0, 0)')
    ax.legend()
    ax.grid(True)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=120, bbox_inches='tight')
    plt.close(fig)
    return True


def main():
    """Print the kinematics checks, simulate both cases, and plot if possible."""
    dt = 0.1
    duration = 4.0
    workspace = Path(__file__).resolve().parent.parent
    plot_path = workspace / 'docs' / 'diff-drive-paths.png'

    v_straight, omega_straight = forward(2.0, 2.0)
    print('Forward, wl = 2.0, wr = 2.0:')
    print(f'  v = {v_straight} m/s, omega = {omega_straight} rad/s')
    print()

    v_turn, omega_turn = forward(1.0, 3.0)
    print('Forward, wl = 1.0, wr = 3.0:')
    print(f'  v = {v_turn} m/s, omega = {omega_turn} rad/s')
    print()

    wl_back, wr_back = inverse(v_turn, omega_turn)
    print('Inverse of the turning body speed:')
    print(f'  wl = {wl_back}, wr = {wr_back}')
    print()

    straight_path = simulate(v_straight, omega_straight, dt, duration)
    turning_path = simulate(v_turn, omega_turn, dt, duration)
    print(f'Simulated {int(round(duration / dt))} steps of dt = {dt} s:')
    print(f'  straight final pose: {format_pose(straight_path[-1])}')
    print(f'  turning final pose:  {format_pose(turning_path[-1])}')
    print()

    if save_paths(straight_path, turning_path, plot_path):
        print(f'Saved paths to {plot_path.relative_to(workspace)}')
    else:
        print('matplotlib did not import; skipped the path plot.')


if __name__ == '__main__':
    main()
