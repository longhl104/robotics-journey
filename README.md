# Robotics Journey

A 12-month public learning log for moving from full-stack software development into robotics software, simulation, and robot learning.

## 12-month goal

Learn robotics by building on existing software skills, publish a portfolio of repositories, READMEs, and demo videos, and prepare for a Robotics Software Engineer role or related robotics software work within months 6–12.

## Chosen direction

**A + B**

- **A:** ROS 2 software, simulation, fleet/cloud robotics, and web dashboards.
- **B:** Physical AI / robot learning with LeRobot.

## Roadmap

| Phase | Focus |
| --- | --- |
| Months 1–2 | Linux, Python/C++ for robotics, practical math, and ROS 2 basics |
| Months 3–4 | ROS 2 and simulation with Gazebo Harmonic, Nav2, MoveIt 2, and a web dashboard |
| Months 5–7 | Real hardware, perception, and Physical AI with LeRobot |
| Months 8–12 | Deeper work on the chosen direction and a public portfolio |

## Tech stack

ROS 2 Jazzy, Docker, Python, C++, Gazebo Harmonic, Angular/TypeScript, AWS, and LeRobot.

Initial environment: ROS 2 Jazzy in Docker (`osrf/ros:jazzy-desktop-full`), VS Code, and Dev Containers.

## Progress

### Week 1

| Item | Status |
| --- | --- |
| Set up Docker, VS Code, Dev Containers, and run `osrf/ros:jazzy-desktop-full` | [ ] |
| Write the first ROS 2 Python node | [ ] |
| Write the first ROS 2 C++ node | [ ] |
| Run turtlesim and control it | [ ] |

## Turtlesim circle with `turtle_controller`

A Python ROS 2 node publishes `geometry_msgs/msg/Twist` on `/turtle1/cmd_vel`. Constant `linear.x` plus constant `angular.z` makes turtle1 drive a circle, then stop.

![TurtleSim circle drawn by turtle_controller](docs/turtlesim-circle.png)

From the workspace root, after sourcing ROS 2:

```bash
source /opt/ros/jazzy/setup.bash
colcon build --packages-select turtle_controller
source install/setup.bash
```

Terminal 1:

```bash
ros2 run turtlesim turtlesim_node
```

Terminal 2:

```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
ros2 run turtle_controller draw_circle
```
