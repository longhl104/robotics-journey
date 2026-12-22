# ROS 2 bags

Notes from recording and replaying `turtle_run` in this Jazzy workspace. Bags live under `bags/`.

## 1. Recording specific topics versus `ros2 bag record -a`

Record only the topics an experiment needs:

```bash
cd bags
ros2 bag record -o turtle_run --topics /turtle1/cmd_vel /turtle1/pose
```

`-o turtle_run` names the bag directory. Stop with `Ctrl+C`. On Jazzy, `--topics` is the current form; a bare topic list still works and prints a deprecation warning.

`ros2 bag record -a` (or `--all`) records every topic currently visible and keeps discovering new ones while recording:

```bash
ros2 bag record -a -o full_run
```

A topic list keeps the bag small and focused on a known experiment. `-a` is useful for a first capture when the useful topics are still unknown. That bag grows faster because it also stores `/rosout`, `/parameter_events`, and every other topic on the graph.

## 2. What `ros2 bag info turtle_run` showed

```bash
ros2 bag info turtle_run
```

This recording reported:

- Storage format: `mcap`
- Duration: `15.199457197s`
- `/turtle1/cmd_vel`: 150 messages (`geometry_msgs/msg/Twist`)
- `/turtle1/pose`: 951 messages (`turtlesim/msg/Pose`)

Total messages: 1101. The bag directory holds `metadata.yaml` and `turtle_run_0.mcap`.

## 3. Playback flags, including `--rate 2.0` and `--loop`

```bash
ros2 bag play turtle_run
ros2 bag play turtle_run --rate 2.0
ros2 bag play turtle_run --loop
```

`--rate` (`-r`) scales playback time. Default `1.0` is real time. `--rate 2.0` plays at double speed, so this 15 s bag finishes in about 8 s.

`--loop` (`-l`) starts the bag again when it ends and keeps playing until `Ctrl+C`.

Restart `turtlesim_node` with no controller running, then play the bag. The recorded `/turtle1/cmd_vel` messages drive turtle1 along the recorded path.

## 4. Why `bags/` is in `.gitignore`

`.gitignore` lists `bags/`. A short turtlesim bag is tens of kilobytes. A real robot bag with cameras, lidar, and TF grows into gigabytes. Those recordings stay local. Git tracks source and notes; anyone who needs a run can record again or copy the bag outside the repo.
