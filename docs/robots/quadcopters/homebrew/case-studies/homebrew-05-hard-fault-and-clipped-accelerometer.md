---
title: "Case Study: Homebrew 05 Hard Fault and Clipped Accelerometer"
author: Max Gardenswartz
updated: 2026-12-10
status: active
applies_to: [apark]
glance: >-
  Homebrew 05 is retired because one of the three accelerometers in its flight controller is stuck reading upward. PX4 hides the fault on most boots, so a drone can look healthy with a broken IMU.
---

## What Happened

On 2026-01-30, while Max was test flying Homebrew 05, it had a hard fault right as he tried to take off. Because it happened at takeoff, the drone flipped, which broke its GPS antenna and may also have broken an accelerometer. Whether it was in Position or Stabilized mode is *Unknown*{ .unknown }. The cause of the hard fault was never found. Max got the drone flying again, and the next day, 2026-01-31, it crashed with uncommanded drift and "toilet bowling" (video and details in [Case Study: Position Mode Instability and Lidar Wiring](position-mode-instability-and-lidar-wiring.md#the-homebrew-05-crash)).

After PX4 1.16.2 and the lidar and optical flow were turned on (2026-05-01), Homebrew 05 flew as expected and was certified. Max later found that one of its accelerometers was broken, and retired it on 2026-12-10.

## The Clipped Accelerometer

The CubePilot Blue flight controller has three accelerometers. On Homebrew 05, one of them is permanently clipped in the upward direction. Max found this in the drone's PX4 log. It also shows up in two other ways:

* PX4 reports accelerometer errors on some boots but not others, because the two good accelerometers usually outvote the bad one.
* Accelerometer calibration in QGC (holding the drone in six poses) always fails with a general error on the upside-down pose, in whatever order the poses are done.

## What Is Unknown

* Whether the flip broke the accelerometer, the accelerometer caused the hard fault, or the Cube was bad from the factory. The two may not be related at all.
* Which of four problems caused the 2026-01-31 crash, alone or together: the clipped accelerometer (if it was already clipped), the custom lidar connector, the lidar and optical flow being turned off, or loose frame screws. See [Case Study: Position Mode Instability and Lidar Wiring](position-mode-instability-and-lidar-wiring.md#the-homebrew-05-crash).

As far as Max has tested, the problem is limited to the flight controller, though this is not fully confirmed. That makes the cause of the hard fault less important: no other Homebrew has had an unexplained hard fault. The only other Homebrew hard faults Max has seen came from a known bug while he was [porting the parameters to PX4 main](porting-the-parameters-to-px4-main.md): the flight controller hard faulted unless Disconnect was pressed in QGC before the USB cable was unplugged ([PX4 issue #29346](https://github.com/PX4/PX4-Autopilot/issues/29346), "Cube Orange+: hardfault after arming following a USB unplug"). The issue names the Cube Orange+, but Max verified it on the lab's CubePilot Blues too. It was closed on 2026-11-19.

## Making It Flyable Again

Nothing else is known to be wrong with Homebrew 05. Its carrier board is likely fine, so someone only needs to pull out the Cube and replace it, then calibrate the sensors again.

## Lessons

* Three IMUs hide a broken one. PX4 outvotes a bad accelerometer on most boots, so an error that appears only on some boots is worth chasing.
* If one pose of the accelerometer calibration always fails, suspect the accelerometer, and check the PX4 log.
* Save the log of every flight. The log is what showed the clipping.

## Related

* [Case Study: Position Mode Instability and Lidar Wiring](position-mode-instability-and-lidar-wiring.md)
* [Known Issues](../known-issues.md#status-of-each-homebrew)
