"""Planar 2-link arm forward and inverse kinematics, with an animation."""

import math
import os
from pathlib import Path

L1 = 0.30
L2 = 0.20
ZERO_EPS = 1e-12
FPS = 20
HOLD_SECONDS = 1.0
MOVE_SECONDS = 1.5


def snap_zero(value):
    """Replace tiny floating-point leftovers with 0.0."""
    return 0.0 if abs(value) < ZERO_EPS else value


def forward(q1, q2):
    """Return the end-effector position (x, y) from joint angles."""
    x = L1 * math.cos(q1) + L2 * math.cos(q1 + q2)
    y = L1 * math.sin(q1) + L2 * math.sin(q1 + q2)
    return (snap_zero(x), snap_zero(y))


def inverse(x, y):
    """Return joint angles (q1, q2) that reach (x, y), with q2 in [0, pi]."""
    reach_sq = x * x + y * y
    cos_q2 = (reach_sq - L1 * L1 - L2 * L2) / (2.0 * L1 * L2)
    cos_q2 = max(-1.0, min(1.0, cos_q2))
    q2 = math.acos(cos_q2)
    q1 = math.atan2(y, x) - math.atan2(
        L2 * math.sin(q2), L1 + L2 * math.cos(q2))
    return (snap_zero(q1), snap_zero(q2))


def joint_positions(q1, q2):
    """Return base, elbow, and end-effector coordinates."""
    elbow = (L1 * math.cos(q1), L1 * math.sin(q1))
    end = forward(q1, q2)
    return ((0.0, 0.0), elbow, end)


def format_xy(point):
    """Format a planar point as (x, y)."""
    return f'({point[0]}, {point[1]})'


def format_angles(q1, q2):
    """Format the two joint angles."""
    return f'({q1}, {q2})'


def ease(t):
    """Cosine ease from 0 to 1."""
    return 0.5 - 0.5 * math.cos(math.pi * t)


def hold_frames(q1, q2, show_target):
    """Repeat one pose for the hold duration."""
    count = int(round(HOLD_SECONDS * FPS))
    return [(q1, q2, show_target)] * count


def move_frames(start, end, show_target):
    """Interpolate smoothly from start angles to end angles."""
    count = int(round(MOVE_SECONDS * FPS))
    frames = []
    for step in range(1, count + 1):
        blend = ease(step / count)
        q1 = start[0] + (end[0] - start[0]) * blend
        q2 = start[1] + (end[1] - start[1]) * blend
        frames.append((q1, q2, show_target))
    return frames


def build_frames(demo_poses, inverse_target, inverse_angles):
    """Build the pose sequence: 3 held poses, then the inverse demo."""
    frames = []
    frames.extend(hold_frames(demo_poses[0][0], demo_poses[0][1], False))
    frames.extend(move_frames(demo_poses[0], demo_poses[1], False))
    frames.extend(hold_frames(demo_poses[1][0], demo_poses[1][1], False))
    frames.extend(move_frames(demo_poses[1], demo_poses[2], False))
    frames.extend(hold_frames(demo_poses[2][0], demo_poses[2][1], False))

    home = demo_poses[0]
    frames.extend(move_frames(demo_poses[2], home, True))
    frames.extend(hold_frames(home[0], home[1], True))
    frames.extend(move_frames(home, inverse_angles, True))
    frames.extend(hold_frames(inverse_angles[0], inverse_angles[1], True))
    return frames


def draw_arm(ax, q1, q2, target, show_target):
    """Draw the two links, joints, end effector, and optional target."""
    base, elbow, end = joint_positions(q1, q2)
    ax.clear()
    ax.plot(
        [base[0], elbow[0]], [base[1], elbow[1]],
        color='#1f77b4', linewidth=6, solid_capstyle='round', label='link 1')
    ax.plot(
        [elbow[0], end[0]], [elbow[1], end[1]],
        color='#ff7f0e', linewidth=6, solid_capstyle='round', label='link 2')
    ax.scatter(
        [base[0], elbow[0], end[0]],
        [base[1], elbow[1], end[1]],
        c=['#222222', '#1f77b4', '#d62728'],
        s=50,
        zorder=3,
    )
    if show_target:
        ax.scatter(
            [target[0]], [target[1]],
            c='#2ca02c', s=80, marker='o', zorder=4, label='target')
    ax.set_xlim(-0.60, 0.60)
    ax.set_ylim(-0.60, 0.60)
    ax.set_aspect('equal', adjustable='box')
    ax.set_xlabel('x (m)')
    ax.set_ylabel('y (m)')
    ax.grid(True)
    ax.legend(loc='upper right')
    ax.set_title(
        f'end ({end[0]:.3f}, {end[1]:.3f})\n'
        f'q1 = {q1:.3f} rad   q2 = {q2:.3f} rad')


def make_animation(frames, target):
    """Create a matplotlib figure and animation for the frame list."""
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation

    fig, ax = plt.subplots(figsize=(6.4, 6.6))
    fig.subplots_adjust(top=0.86, bottom=0.10, left=0.12, right=0.96)

    def update(frame):
        q1, q2, show_target = frame
        draw_arm(ax, q1, q2, target, show_target)
        return []

    animation = FuncAnimation(
        fig,
        update,
        frames=frames,
        interval=1000.0 / FPS,
        blit=False,
        repeat=False,
    )
    return fig, animation


def save_gif(frames, target, output_path):
    """Save the arm animation as a GIF."""
    import matplotlib
    matplotlib.use('Agg', force=True)
    import matplotlib.pyplot as plt
    from matplotlib.animation import PillowWriter

    fig, animation = make_animation(frames, target)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    animation.save(output_path, writer=PillowWriter(fps=FPS))
    plt.close(fig)


def window_can_open():
    """Return True if a matplotlib window can be created."""
    if not os.environ.get('DISPLAY') and not os.environ.get('WAYLAND_DISPLAY'):
        return False
    try:
        import matplotlib
        matplotlib.use('TkAgg', force=True)
        import matplotlib.pyplot as plt
        fig = plt.figure()
        fig.canvas.draw()
        plt.close(fig)
        return True
    except Exception:
        return False


def play_animation(frames, target):
    """Play the animation on screen, then close the window."""
    import matplotlib
    matplotlib.use('TkAgg', force=True)
    import matplotlib.pyplot as plt

    fig, animation = make_animation(frames, target)
    duration = len(frames) / FPS
    plt.pause(duration + 0.3)
    plt.close(fig)
    return animation


def print_pose_checks(demo_poses):
    """Print forward ends and the angles recovered by inverse."""
    recovered = []
    for index, (q1, q2) in enumerate(demo_poses, start=1):
        end = forward(q1, q2)
        q1_back, q2_back = inverse(end[0], end[1])
        recovered.append((end, (q1_back, q2_back)))
        print(f'Pose {index}: q1 = {q1}, q2 = {q2}')
        print(f'  forward end: {format_xy(end)}')
        print(f'  inverse angles: {format_angles(q1_back, q2_back)}')
        print()
    return recovered


def main():
    """Check the three poses, save the GIF, and play it if a window can open."""
    workspace = Path(__file__).resolve().parent.parent
    gif_path = workspace / 'docs' / 'planar-arm.gif'
    demo_poses = [
        (0.0, 0.0),
        (math.pi / 2.0, 0.0),
        (0.0, math.pi / 2.0),
    ]
    inverse_target = (0.30, 0.20)

    print_pose_checks(demo_poses)

    inverse_angles = inverse(inverse_target[0], inverse_target[1])
    print(f'Inverse demo target: {format_xy(inverse_target)}')
    print(f'  inverse angles: {format_angles(*inverse_angles)}')
    print(f'  forward check: {format_xy(forward(*inverse_angles))}')
    print()

    frames = build_frames(demo_poses, inverse_target, inverse_angles)
    save_gif(frames, inverse_target, gif_path)
    print(f'Saved animation to {gif_path.relative_to(workspace)}')

    if window_can_open():
        print('Playing the animation on screen.')
        play_animation(frames, inverse_target)
    else:
        print('A matplotlib window could not open; the GIF is enough.')


if __name__ == '__main__':
    main()
