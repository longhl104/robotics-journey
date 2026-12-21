# Linux for robotics

Cheatsheet from the Jazzy Dev Container on serial devices, USB, ROS 2 networking, and SSH for headless robots.

## 1. `/dev/tty*`, `dialout`, and udev rules

Linux exposes terminals and serial ports as character devices under `/dev`. `ls -la /dev/tty*` lists them. The leading `c` means character device. Typical names on a robot PC:

- `/dev/tty` is the current controlling terminal.
- `/dev/ttyS*` is a built-in UART.
- `/dev/ttyUSB*` is a USB-to-serial adapter (CP210x, FTDI, CH340).
- `/dev/ttyACM*` is a USB CDC device, common on Arduinos and some lidars.

On Ubuntu, udev’s default rule assigns those USB serial nodes to group `dialout` with mode `0660`. A normal listing looks like `crw-rw---- 1 root dialout ... /dev/ttyUSB0`. A user outside `dialout` then gets `Permission denied` when a ROS driver opens the port.

```bash
id
groups
sudo usermod -aG dialout $USER
```

`-aG` appends `dialout` and keeps existing groups. Log out and back in so the new membership is loaded.

`/dev/ttyUSB0` and `/dev/ttyUSB1` follow plug order, so the numbers can swap after a reboot or reconnect. Local udev rules in `/etc/udev/rules.d/` match a device by USB vendor and product ID and add a stable symlink such as `/dev/lidar`:

```udev
SUBSYSTEM=="tty", ATTRS{idVendor}=="10c4", ATTRS{idProduct}=="ea60", \
  GROUP="dialout", MODE="0660", SYMLINK+="lidar"
```

Reload with `sudo udevadm control --reload-rules && sudo udevadm trigger`. If two adapters share the same IDs, also match `ATTRS{serial}`.

This container ran as `root`, so group checks were less visible. The `ubuntu` account is already in `dialout`. `/etc/udev/rules.d/` and `udevadm` are absent here because the image has no udev daemon; a real robot Ubuntu install does.

## 2. USB inspection (`lsusb`, `dmesg`, `/dev/serial/by-id`)

Plug in the LiDAR or servo adapter, then inspect in this order:

```bash
lsusb
dmesg -w
ls -l /dev/ttyUSB* /dev/ttyACM* /dev/serial/by-id/
```

`lsusb` lists USB devices and their `vendor:product` IDs, for example `10c4:ea60` for a Silicon Labs CP210x. Those IDs go into the udev rule. `dmesg -w` follows kernel messages as the adapter enumerates and the kernel creates `ttyUSB0`.

Ubuntu’s stock `60-serial.rules` already creates stable links:

- `/dev/serial/by-id/...` follows the adapter’s bus, serial number, and interface.
- `/dev/serial/by-path/...` follows the USB port path.

`by-id` is the usual choice when a launch file needs a name that survives `ttyUSB0` becoming `ttyUSB1`. A custom `/dev/lidar` symlink is the same idea with a shorter name.

In this container, `lsusb` is installed and prints nothing useful because `/sys/bus/usb` is missing, and `dmesg` cannot read the kernel buffer. Those commands belong on the robot PC or a host with the USB device attached.

## 3. Networking (`ip a`, `ss -tulnp`, `ROS_DOMAIN_ID`, `ros2 doctor --report`)

```bash
ip a
ss -tulnp
```

`ip a` shows interfaces and addresses. Here `lo` is `127.0.0.1` and `eth0` is `172.17.0.2/16` on the Docker bridge. ROS 2 discovery uses those interfaces. `ss -tulnp` lists listening TCP and UDP sockets and the owning process. DDS discovery and data use UDP, so a running ROS graph shows up as UDP listeners.

`ROS_DOMAIN_ID` partitions that graph. Nodes discover each other only when they share the same ID. Unset means domain `0`.

```bash
# Terminal 1
ROS_DOMAIN_ID=10 ros2 run py_pubsub talker

# Terminal 2
ROS_DOMAIN_ID=20 ros2 topic list    # no /topic
ROS_DOMAIN_ID=10 ros2 topic list    # sees /topic
```

Fast DDS maps the domain onto UDP ports with `7400 + 250 * ROS_DOMAIN_ID`. Domain 0 sits near `7400`, domain 10 near `9900`. Set the ID in every shell before starting nodes.

```bash
ros2 doctor --report
```

The network section should match `ip a`. The RMW section names the middleware. Jazzy’s default is `rmw_fastrtps_cpp` when `RMW_IMPLEMENTATION` is unset. Doctor reports the domain of the shell that runs it, so a talker on domain 10 is invisible to `ros2 doctor --report` on domain 0.

## 4. SSH keys and port forwarding for headless robots

A Pi or Jetson often has no monitor. SSH is the login path. Generate the key on the laptop:

```bash
ssh-keygen -t ed25519 -C "laptop-to-robot"
```

That writes private key `~/.ssh/id_ed25519` and public key `~/.ssh/id_ed25519.pub`. Keep the private key on the laptop. A passphrase protects it if the disk is copied.

Install the public key on the robot:

```bash
ssh-copy-id user@robot-ip
ssh user@robot-ip
```

`ssh-copy-id` appends the public key to `~/.ssh/authorized_keys` on the robot. After that, `ssh` can log in with the key. Confirm the host fingerprint the first time so it is stored in `~/.ssh/known_hosts`.

A robot dashboard bound to the robot’s own localhost should stay off the LAN. Forward it over SSH:

```bash
ssh -N -L 8080:localhost:8080 user@robot-ip
```

`-L 8080:localhost:8080` means laptop port `8080` forwards to `localhost:8080` as seen from the robot. Open `http://localhost:8080` on the laptop while that session stays open. `-N` forwards without starting a remote shell. If laptop port 8080 is busy, use `-L 18080:localhost:8080` and browse `http://localhost:18080`.
