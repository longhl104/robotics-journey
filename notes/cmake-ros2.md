# CMake in `cmake_practice`

Notes from `src/cmake_practice/CMakeLists.txt`.

## `find_package`

`find_package` locates a dependency so CMake can use it. This file finds `ament_cmake` for the ROS 2 CMake helpers, then `rclcpp` and `std_msgs` so `counter_node` can compile and link against them.

## `add_library`

`add_library(counter src/counter.cpp)` builds the `counter` library from `src/counter.cpp`. That library holds the `Counter` class with no ROS code.

## `add_executable`

`add_executable(counter_node src/counter_node.cpp)` builds the `counter_node` executable from `src/counter_node.cpp`. That binary is the node `ros2 run cmake_practice counter_node` starts.

## `ament_target_dependencies`

`ament_target_dependencies(counter_node rclcpp std_msgs)` attaches the ROS packages `rclcpp` and `std_msgs` to `counter_node`, including their headers, libraries, and transitive dependencies.

## `target_link_libraries`

`target_link_libraries(counter_node counter)` links the `counter_node` executable to the `counter` library so the node can call `Counter::next()`.

## `install`

`install` copies build outputs into the install space. This file installs the `counter` library under `lib`, the `counter_node` executable under `lib/cmake_practice`, and the `include/` headers under `include`.
