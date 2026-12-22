# Reading turtlesim

Notes from the `jazzy` branch of `ros/ros_tutorials`: `turtlesim/src/turtlesim.cpp`, `turtlesim/src/turtle_frame.cpp`, and `turtlesim/src/turtle.cpp`.

## 1. What `turtlesim.cpp` creates, and where the ROS 2 node is made

`turtlesim.cpp` is the program entry. `main` constructs a `TurtleApp` (a `QApplication`) and returns `app.exec()`.

The ROS 2 node is made in the `TurtleApp` constructor: `rclcpp::init(argc, argv)` then `nh_ = rclcpp::Node::make_shared("turtlesim")`. That shared node is stored on `TurtleApp::nh_`. The destructor later calls `rclcpp::shutdown()`.

`TurtleApp::exec` then creates the Qt window: `turtlesim::TurtleFrame frame(nh_)`, `frame.show()`, and `QApplication::exec()`. `TurtleFrame` receives the already-created node; it does not make a second one.

## 2. Where `reset` and `spawn` are registered

Both services are registered in the `TurtleFrame` constructor in `turtle_frame.cpp`:

- `reset_srv_` is `nh_->create_service<std_srvs::srv::Empty>("reset", ...)`, bound to `TurtleFrame::resetCallback`.
- `spawn_srv_` is `nh_->create_service<turtlesim::srv::Spawn>("spawn", ...)`, bound to `TurtleFrame::spawnCallback`.

`resetCallback` clears `turtles_`, resets `id_counter_` to 0, spawns a new turtle at the window center with `spawnTurtle("", ...)`, and calls `clear()`. `spawnCallback` calls `spawnTurtle(req->name, req->x, req->y, req->theta)` and writes the resulting name into `res->name`. The first turtle is also created in that same constructor with `spawnTurtle("", width_in_meters_ / 2.0, height_in_meters_ / 2.0, 0)`, which names it `turtle1`.

## 3. Where one turtle subscribes to `/turtle1/cmd_vel`

The subscription is created in the `Turtle` constructor in `turtle.cpp`:

```cpp
velocity_sub_ = nh_->create_subscription<geometry_msgs::msg::Twist>(
  real_name + "/cmd_vel", qos, std::bind(
    &Turtle::velocityCallback, this,
    std::placeholders::_1));
```

The message type is `geometry_msgs::msg::Twist`. For the default turtle, `real_name` is `"turtle1"`, so the topic is `turtle1/cmd_vel` (`/turtle1/cmd_vel` on the graph). Incoming messages are handled by `Turtle::velocityCallback`, which stores `linear.x`, optional `linear.y` when holonomic, and `angular.z`.

## 4. Where `/turtle1/pose` is published

The publisher is created in the same `Turtle` constructor:

```cpp
pose_pub_ = nh_->create_publisher<turtlesim::msg::Pose>(real_name + "/pose", qos);
```

The actual publish happens in `Turtle::update`. After motion is applied, that function fills a `turtlesim::msg::Pose` with `x`, `y`, `theta`, `linear_velocity`, and `angular_velocity`, then calls `pose_pub_->publish(std::move(p))`. For `turtle1` that topic is `/turtle1/pose`. `TurtleFrame::updateTurtles` is what calls `Turtle::update` on the Qt timer.

## 5. How `teleport_absolute` and `teleport_relative` differ in the stored request

Both callbacks push a `TeleportRequest` onto `teleport_requests_`. The constructor of that struct is `(x, y, theta, linear, relative)`.

`Turtle::teleportAbsoluteCallback` stores:

```cpp
TeleportRequest(req->x, req->y, req->theta, 0, false)
```

That is a world pose: requested `x`, `y`, and `theta`, with `linear` set to 0 and `relative` set to false.

`Turtle::teleportRelativeCallback` stores:

```cpp
TeleportRequest(0, 0, req->angular, req->linear, true)
```

That is a body-frame move: `x` and `y` set to 0, `theta` taken from `req->angular`, `linear` taken from `req->linear`, and `relative` set to true.

`Turtle::update` later applies the queued requests. A relative request adds `theta` to the current heading and then moves along that heading by `linear`. An absolute request sets position to `(x, y)` (with the window y-flip) and sets heading to `theta`.
