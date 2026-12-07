---
title: Installation Help
author: "Max Gardenswartz, Brandon Fallin"
updated: 2026-12-07
applies_to: [apark, indoor-lab]
glance: >-
  The lab-specific steps and fixes that the vendor install guides lack, for Ubuntu, ROS 2 Humble, QGroundControl, Gazebo and MAVROS. Read a tool's section before you install it.
---

Everything on this page runs on a Linux computer. The versions and download links are on [Software We Use](software-we-use.md).

Only what the vendor guides lack. The steps for the simulation setup come in this order: ROS 2, QGroundControl, Gazebo, PX4, then MAVROS.

## Ubuntu

All the park's equipment requires **Ubuntu 22.04.5 (Jammy Jellyfish)** for complete functionality of the park's resources (ROS 2 Humble needs it). Keep the version you installed and **never update Ubuntu**.

For a complete tutorial on running Linux in a virtual machine on Windows for a general ROS 2 project, see [Ubuntu in VMware](ubuntu-in-vmware.md) (written steps) or [Ubuntu in VirtualBox](ubuntu-in-virtualbox.md) (video). Apple Silicon Macs are not covered by either: they need an ARM-based Ubuntu, and some things, such as GPU acceleration for Gazebo, will not work.

!!! note "Virtual Machine Disk Space"
    For general tutorials and work, 20 GB of allocated disk space works well. For larger projects with PX4 and Gazebo, 20 GB is not sufficient. Allocate a minimum of 40 GB, and 50 to 60 GB for good overall performance.

## ROS 2 Humble

The installation steps are exactly the same as in the vendor guide linked on Software We Use. A video walkthrough:

<iframe width="560" height="315" src="https://www.youtube.com/embed/tvToTLZQkZI" title="ROS 2 Humble install walkthrough" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

To test the installation, run the talker example from the vendor guide in one terminal:

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_cpp talker
```

Run the listener in another terminal:

```bash
source /opt/ros/humble/setup.bash
ros2 run demo_nodes_py listener
```

The talker should say it is publishing messages and the listener should say it heard them. This verifies both the C++ and Python APIs.

## QGroundControl (QGC)

--8<-- "qgc-ubuntu-warning.md"

In a new terminal, add yourself to the dialout group, remove ModemManager, and install the packages QGC needs:

```bash
sudo usermod -a -G dialout $USER
sudo apt-get remove modemmanager -y
sudo apt install gstreamer1.0-plugins-bad gstreamer1.0-libav gstreamer1.0-gl -y
sudo apt install libfuse2 -y
sudo apt install libxcb-xinerama0 libxkbcommon-x11-0 libxcb-cursor-dev -y
```

Download `QGroundControl.AppImage` from the download link on Software We Use, move it to a folder of your choice (for example `~/Downloads`), make it executable, and run it:

```bash
chmod +x ~/Downloads/QGroundControl.AppImage
~/Downloads/QGroundControl.AppImage
```

## Gazebo

Autonomy Park SITL uses Gazebo Harmonic. Install it following the vendor guide linked on Software We Use.

## Planned Change: MAVROS to uXRCE-DDS

The lab plans to move offboard control of the quadcopters from MAVROS to the Micro XRCE-DDS Agent (uXRCE-DDS), PX4's native connection to ROS 2. Nothing changes yet: MAVROS is still the path described on this page as of 2026-10-21.

Why: MAVROS does not support torque-level offboard commands, and uXRCE-DDS does. In the lab's current setup, though, using uXRCE-DDS means giving up RTK. As of PX4 1.17.0 (and so 1.16.2), the Micro XRCE-DDS Agent exposes no topic for serving RTK corrections. With MAVROS, an NTRIP client on a companion computer publishes them to `<mavros_namespace>/mavros/gps_rtk/send_rtcm`.

A PX4 change Max test flew for the PX4 devs addresses that. [PX4 pull request #29368](https://github.com/PX4/PX4-Autopilot/pull/29368) will let ROS 2 applications send RTK (RTCM) corrections to PX4 over uXRCE-DDS. As of 2026-11-10 it is merged, but is not part of any stable PX4 release (the release that will include it: *Unknown*{ .unknown }). To experiment with torque-level control together with RTK, you must build mainline PX4 and port every parameter to the current [PX4 parameter reference](https://docs.px4.io/main/en/advanced_config/parameter_reference).

## MAVROS

In a new terminal, install MAVROS and its dependencies:

```bash
sudo apt install ros-humble-mavros ros-humble-mavros-extras
sudo apt install ros-humble-geographic-msgs
sudo apt install geographiclib-tools
sudo apt install libgeographic-dev
sudo apt install geographiclib-doc
```

Create the GeographicLib directories if they do not exist:

```bash
sudo mkdir -p /usr/share/GeographicLib/geoids
sudo mkdir -p /usr/share/GeographicLib/gravity
sudo mkdir -p /usr/share/GeographicLib/magnetic
```

Install the egm96-5 dataset manually:

```bash
sudo geographiclib-get-geoids egm96-5
```

With PX4 running in a separate terminal (see above), launch MAVROS. It connects to PX4 over MAVLink. Autonomy Park SITL does this for you.

```bash
source /opt/ros/humble/setup.bash
ros2 launch mavros px4.launch fcu_url:="udp://:14540@127.0.0.1:14557"
```