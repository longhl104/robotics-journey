# ROS 2 bags

Cheatsheet from recording and replaying `turtlesim` in this Jazzy workspace. Bags are written under `bags/`, which Git ignores.

## 1. Record specific topics, or everything with `-a`

`ros2 bag record` stores timestamped messages so a run can be inspected or replayed later. Record from `bags/` so the output stays in the ignored directory.

Record only the topics you need:

```bash
cd bags
ros2 bag record -o turtle_run --topics /turtle1/cmd_vel /turtle1/pose
```

Stop with `Ctrl+C`. `-o turtle_run` names the bag directory. On Jazzy, `--topics` is the current form; a bare topic list still works and prints a deprecation warning.

`-a` (or `--all`) records every topic and service currently visible, and keeps discovering new ones while recording:

```bash
ros2 bag record -a -o full_run
```

Use a topic list for a known experiment. Use `-a` for a first capture when the useful topics are not known yet. `-a` grows faster because it also stores `/rosout`, `/parameter_events`, camera streams, and anything else on the graph.

`turtle_run` held two topics for about 15 seconds:

- `/turtle1/cmd_vel` — `geometry_msgs/msg/Twist`, 150 messages
- `/turtle1/pose` — `turtlesim/msg/Pose`, 951 messages

## 2. Inspect a bag with `ros2 bag info`

```bash
ros2 bag info turtle_run
```

The useful fields are storage id, duration, message counts, and topic types. This Jazzy bag reported:

```text
Storage id:        mcap
Duration:          15.199457197s
Messages:          1101
Topic: /turtle1/cmd_vel | Type: geometry_msgs/msg/Twist | Count: 150
Topic: /turtle1/pose    | Type: turtlesim/msg/Pose     | Count: 951
```

Jazzy’s default storage is `mcap`. The bag directory contains `metadata.yaml` and `turtle_run_0.mcap`.

## 3. Playback flags: `--rate` and `--loop`

Restart `turtlesim_node` with no controller publishing `/turtle1/cmd_vel`, then play the bag. The recorded twists drive the turtle.

```bash
ros2 bag play turtle_run
ros2 bag play turtle_run --rate 2.0
ros2 bag play turtle_run --rate 0.5 --loop
```

`--rate` (`-r`) scales playback time. `1.0` is real time, `2.0` is double speed, `0.5` is half speed. A 15 s bag finishes in about 15 s at rate 1 and about 8 s at rate 2.

`--loop` (`-l`) starts the bag again when it ends and keeps playing until `Ctrl+C`. Combine it with `--rate` for a repeating fixture.

On this run, both speeds kept turtle1 on the recorded circle with no controller running. The stop point was close at normal speed and farther along the same curve at double speed, because turtlesim integrates the faster command stream on its own clock.

Other playback flags worth knowing:

```bash
ros2 bag play turtle_run --topics /turtle1/cmd_vel
ros2 bag play turtle_run --clock
```

`--topics` replays only the listed topics. `--clock` publishes `/clock` so nodes with `use_sim_time` can follow bag time.

## 4. Why `bags/` is gitignored

`.gitignore` contains `bags/`. A short turtlesim bag is tens of kilobytes. A real robot bag with cameras, lidar, and TF grows into gigabytes. Those files are recordings, not source. Anyone who needs the run can record again or copy the bag outside Git. Committing them would bloat the repo and is hard to undo after a push.
