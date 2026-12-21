# ROS 2 workspace and colcon

Notes from building `cpp_pubsub`, `py_pubsub`, and `turtle_controller` in this Jazzy workspace.

## 1. Underlay vs overlay

The underlay is the ROS 2 install already on the machine. Here that is Jazzy at `/opt/ros/jazzy`. Sourcing `/opt/ros/jazzy/setup.bash` puts those packages, libraries, and messages on the environment.

The overlay is this repo after `colcon build`. Sourcing `install/setup.bash` stacks the workspace packages on top of the underlay. Commands such as `ros2 run turtle_controller draw_circle` then find local nodes, while `rclpy`, `geometry_msgs`, and `turtlesim` still come from the underlay.

Typical order in a new shell:

```bash
source /opt/ros/jazzy/setup.bash
source install/setup.bash
```

## 2. What `build/`, `install/`, and `log/` hold

`colcon build` writes three generated directories at the workspace root:

- `build/` holds intermediate compile and setup artifacts for each package (CMake files, object files, Python build copies).
- `install/` holds the files a sourced overlay actually uses: executables, Python entry points, `package.xml` copies, and the `setup.bash` scripts.
- `log/` holds colcon’s build logs, which are useful when a package fails.

`.gitignore` excludes all three because they are machine-local output. Anyone cloning the repo can regenerate them with `colcon build`. Committing them would add large, path-specific files that go stale as soon as source changes.

## 3. What `--symlink-install` does for Python vs C++

Without `--symlink-install`, colcon copies installed files into `install/`. After editing source, you rebuild so the overlay sees the change.

With `--symlink-install`, colcon prefers symbolic links back to the source (or a thin build copy) instead of copying.

- Python: modules and resource files can be linked to `src/`, so editing a `.py` file is often enough; a rebuild is mainly needed when `setup.py` entry points or package metadata change.
- C++: the compiler still has to produce binaries in `build/`. `--symlink-install` can link those built binaries into `install/`, which saves a copy step. Source edits still need a rebuild because C++ must be compiled.

This workspace is mounted from a Windows drive (`D:\`) through WSL’s 9p filesystem, which rejects symbolic links. `--symlink-install` then fails with `Operation not permitted`. Plain `colcon build` succeeds here because it copies files.

## 4. What `package.xml` vs `setup.py` vs `CMakeLists.txt` each control

`package.xml` is the ROS package manifest. Every package in `src/` has one. It declares the package name, license, maintainer, dependencies (`rclpy`, `rclcpp`, `std_msgs`, `turtlesim`, and so on), and the build type (`ament_python` or `ament_cmake`). Tools such as `rosdep` and `colcon` read this file to know what the package is and what it needs.

`setup.py` is the Python packaging file used by `ament_python` packages such as `py_pubsub` and `turtle_controller`. It lists the Python modules to install and the `console_scripts` entry points that `ros2 run` launches, for example `draw_circle = turtle_controller.draw_circle:main`.

`CMakeLists.txt` is the C++ build recipe used by `ament_cmake` packages such as `cpp_pubsub`. It finds dependencies, compiles executables (`talker`, `listener`), and installs them under `lib/cpp_pubsub`.

Python packages use `package.xml` + `setup.py`. C++ packages use `package.xml` + `CMakeLists.txt`.

## 5. What `rosdep` does on a fresh clone

A clone of this repo contains source and `package.xml` files. It does not contain the system libraries those packages need.

On a fresh machine, `rosdep` reads the declared dependencies from every `package.xml` under `src/` and maps ROS names (`rclcpp`, `geometry_msgs`, `turtlesim`) to OS packages. Then:

```bash
rosdep check --from-paths src --ignore-src
rosdep install --from-paths src --ignore-src -r -y
```

`--from-paths src` scans the workspace packages. `--ignore-src` skips dependencies that are themselves source packages in this repo, so rosdep only looks for things that must already exist on the system or underlay. `-r` continues past individual install errors, and `-y` accepts the package-manager prompts.

After that, `colcon build` can compile against those libraries. In this Jazzy container the check already reported that every declared dependency was satisfied.
