# C++17 in `cpp17_basics_node`

Notes from `src/cpp17_basics/src/cpp17_basics_node.cpp`. The package requires C++17 in `CMakeLists.txt` with `set(CMAKE_CXX_STANDARD 17)`.

## `auto`

`auto` lets the compiler deduce a variable’s type from its initializer, which keeps ROS 2 types readable when they are long. In this node, `auto` holds the publisher from `create_publisher`, the timer from `create_wall_timer`, the `std_msgs::msg::String` message in the timer callback, and the node created in `main`.

## `std::shared_ptr`

`std::shared_ptr` is a smart pointer that owns an object and frees it when the last owner goes away. `main` creates the node with `std::make_shared<Cpp17BasicsNode>()`, and the publisher is kept as the `rclcpp` alias `rclcpp::Publisher<std_msgs::msg::String>::SharedPtr`.

## Lambda

A lambda is an anonymous function that can capture surrounding state. The timer callback is the lambda `[this]() { ... }`, which captures the node so it can read `label`, increment `count_`, and publish on `/cpp17_chatter` once per second.

## `std::optional<std::string>`

`std::optional<std::string>` stores either a string or no value. `read_label()` returns that type for the `label` parameter: a missing or empty parameter becomes `std::nullopt` and the node logs that no label was set; a real value is included in the published message.
