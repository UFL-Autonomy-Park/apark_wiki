---
title: "Case Study: Position Mode Instability and Lidar Wiring"
author: Max Gardenswartz
updated: 2026-12-10
status: active
applies_to: [apark]
glance: >-
  Through the 2025-2026 school year, many Homebrews flew well in Stabilized mode but drifted, twitched or crashed in Position mode. Sensor settings and a miswired lidar were behind it, and the bad wiring still burns out sensors.
---

<figure markdown="span">
  <video src="../../../../../videos/homebrew-05-crash-2026-01-31.mp4" autoplay loop muted playsinline controls width="100%"></video>
  <figcaption>Homebrew 05 crash, 2026-01-31: manual flight in Position mode with uncommanded drift and toilet bowling.</figcaption>
</figure>

--8<-- "lidar-wiring-danger.md"

!!! note "Written From Memory"
    This page comes from flight notes, a few PX4 logs, and Max's memory, not from a full log analysis. Not every Homebrew was retested after each change, because flying 20 Homebrews for every change was not practical.

## The Short Version

* Position mode instability went away after the lidar and optical flow were turned on in PX4, on 2026-05-01.
* Separately, the lidar on about half of the Homebrews was wired with a custom connector. This made the distance reading flicker, may have disturbed PX4's position estimate, and slowly burns out the lidar and other CAN sensors. Wiring the lidar with its included cable on I2C 2 stopped the flicker.
* Since 2026-10, the Homebrews fly with RTK corrections, and with RTK they hold position without the lidar or optical flow. Leave them on anyway unless you have a reason not to (see [Lidar and Optical Flow with RTK](#lidar-and-optical-flow-with-rtk)).
* Whether these were two problems or one problem all along is unknown (see [One Problem or Two?](#one-problem-or-two)).

## The Pattern

The Homebrews were built during the 2025-2026 school year, and Max test flew each one manually as it was built. None of these flights used RTK corrections. Flight tests up to 2026-01-16, on PX4 1.16.0, showed two kinds of Homebrew:

* "Perfect drones": Homebrews 02, 07 and 09 held position with no movement when the sticks were centered in Position mode (the expected behavior), and also handled well in Stabilized mode. They were certified as ready for future autonomy experiments.
* Homebrews that handled well in Stabilized mode but not in Position mode: Homebrew 04 twitched and crashed one day, breaking the landing gear. Homebrews 08, 11 and 12 drifted, wandered up to 2 m, or twitched and crashed.

The problem was intermittent. A Homebrew could fly well for 5 minutes at a time after a few restarts, and then, after one particular restart, twitch and crash within the first 20 seconds while the pilot was only trying to hold position (no stick input in Position mode).

Stabilized mode was always fine on every Homebrew, so the problem was in the position estimate or the position controller, not in the motors or the airframe.

## What Was Tried

| Date | Homebrew | What was tried | Result |
|---|---|---|---|
| 2026-01-23 | 05 | Set `EKF2_MULTI_IMU` to 1 from the usual 3. | Position mode still performed badly. |
| 2026-01-23 | 12 | Reflashed the whole OS and rewrote all parameters. | Perfect hover for 2 to 3 minutes, then aggressive drift and low-frequency oscillation, then a violent twitch that forced a crash landing from about 2 m. |
| 2026-01-30 | 05 | Flew repeatedly, with and without restarting. | About every fourth flight was perfect. A hard fault of unknown origin, right at takeoff, flipped the drone and broke the GPS antenna. |
| 2026-01-30 | 08 | Flew in Position mode with a bad fix. | Twitched and crashed after 12 seconds. |
| 2026-02-06 | 11 | Tested the vibration hypothesis: remounted the canopy so it does not touch the flight controller, then recalibrated all sensors. | Stabilized was fine. Altitude mode could not hold altitude, and Position mode could not hold position. It twitched a few seconds in and broke a landing gear while about 1 m off the ground. |

On Homebrew 11, the PX4 log suggested a lidar problem: the lidar measurement was never used for anything. The task that followed was to replace the lidar.

Homebrews 03 and 06 gave more clues on 2026-02-06. Neither climbed when flown over a hill, which suggests the height estimate relied on the barometer only. Both also showed "height estimate unstable" errors on some (but not all) boots, and Homebrew 03 reported the distance sensor's bottom-valid flag as always 0.

## The Homebrew 05 Crash

On 2026-01-31, Homebrew 05 crashed during a manual flight in Position mode. It drifted massively without any command and moved in a random "toilet bowling" pattern (the video at the top of this page). This is a different crash from the flip at takeoff the day before, after which Max got the drone flying again.

Any of four problems, or a mix of them, could have caused this crash:

* The lidar and optical flow were turned off, as on every Homebrew at the time (see [Enabling the Lidar and Optical Flow](#enabling-the-lidar-and-optical-flow)).
* Its lidar was wired with the custom connector, as on about half of the Homebrews (see [What Caused the Flicker](#what-caused-the-flicker)).
* One of its accelerometers may already have been clipped, perhaps from the flip the day before. This problem is specific to Homebrew 05 (see [Case Study: Homebrew 05 Hard Fault and Clipped Accelerometer](homebrew-05-hard-fault-and-clipped-accelerometer.md)).
* Loose frame screws, which caused at least one other toilet-bowling crash in the same school year (see the warning below).


--8<-- "frame-screws-danger.md"

## Enabling the Lidar and Optical Flow

On 2026-05-01 the fleet moved to PX4 1.16.2, and the lidar and optical flow were turned on. Until then they had been off: Max was new to these quadcopters and did not know the sensors were there. Which parameters were off is *Unknown*{ .unknown }: either the driver parameters for the lidar and optical flow, or the estimator parameters `EKF2_RNG_CTRL` and `EKF2_OF_CTRL`, or both. The [Parameters](../parameters.md) template now turns all of them on.

After that, Homebrews 05, 08 and 13 flew as expected and were certified. Homebrew 13 flew three flights each in Stabilized, Altitude and Position modes, all as expected. The Homebrews that had drifted or twitched before stopped doing so, and Max has not seen unexpected drift in Position mode since. Remember that the problem was intermittent and not every Homebrew was retested.

## The Flickering Distance Reading

During bench tests on 2026-05-01 on Homebrew 08, the distance reading (`DISTANCE_SENSOR`, distance field) in QGC's MAVLink Inspector flickered rapidly between a sensible value and 0. The lidar was plugged into the flight controller through the CAN extender with a custom-soldered connector. The reading reacted normally to changes in distance to the ground, and the flicker stopped whenever the battery was disconnected (that is, with the drone powered by USB only).

Upgrading the software did not change it, and other Homebrews with the same parameters behaved the same way. Max could not find the cause for months, so he continued test flying.

The two photos below show the same area of a Homebrew. The circled parts are the lidar wiring.

![A Homebrew's flight controller area with a circled two-wire red and black lead ending in a small white connector, the custom-soldered lidar connector.](../../../../images/homebrew/lidar-wired-incorrectly.jpg){ width="60%" }

*Incorrect: the lidar is wired with a custom-soldered connector. Never power it on.*

![A Homebrew's flight controller area with a circled multi-colored lidar cable plugged into a small black adapter board labeled CON2.](../../../../images/homebrew/lidar-wired-correctly.jpg){ width="60%" }

*Correct: the lidar's included cable on its adapter board.*

## What Caused the Flicker

Max suspected the custom connector long before he could confirm it. The confirmation came after the [Homebrew 03 crash into the net](mavros-link-saturation.md) on 2026-10-09. That crash had nothing to do with the lidar, but the PX4 logs showed that Homebrew 03's lidar and optical flow had stopped working after the drone sat unused for two days: both worked on its successful flight on 2026-10-07 and had failed before the crash.

* **The connector.** Mingyuan (Damian) Gao built the Homebrews. On Brandon Fallin's recommendation, the lidar cable was cut and re-terminated to fit the CAN extender (or sometimes I2C), instead of using the cable included in the lidar's box. Partway through the build, Max suspected this wiring and asked Mingyuan to override that recommendation and use the included cable. That is why about half of the fleet has good lidar wiring and half has the custom connector. The [status table](../known-issues.md#status-of-each-homebrew) shows which Homebrews.
* **Two distance sensors.** The optical flow sensor has its own distance sensor, which Max did not know about. When the battery was connected, the optical flow sensor could publish over CAN, and because of the lidar's wiring the two readings clashed. The 0 was one sensor's reading muting the other; which one muted which is *Unknown*{ .unknown }, and it may have varied.
* **Why simple tests did not show it.** The two sensors sit very close together on the drone, so lifting the drone or moving a finger under it changes both readings at once.
* **Which sensor PX4 used.** This was effectively a coin toss. See [How PX4 Picks a Distance Sensor](#how-px4-picks-a-distance-sensor).
* **The fix.** Max rewired Homebrew 05's lidar with its included cable on I2C 2, not the CAN extender. The flicker was completely gone. This was tested on Homebrew 05 only.

Afterward, `UAVCAN_SUB_RNG` was set to 0 in the [Parameters](../parameters.md) template, so the optical flow sensor's distance reading is not published as a distance sensor. This may not keep it out of the estimate entirely: EKF2 has a fallback that reads the distance inside the optical flow message itself (see [How PX4 Picks a Distance Sensor](#how-px4-picks-a-distance-sensor)). Whether the Here Flow fills in that distance is not verified. If it does, a Homebrew whose lidar is burned out or missing could quietly fall back to a sensor that reaches only about 2 m. A PX4 log from a drone with a dead lidar would answer this. Its range is only about 2 m (according to [CubePilot's Here Flow documentation](https://docs.cubepilot.org/flow-senor/here-flow)), and the lidar, an LW20/c, is the sensor that was meant to be used all along.

## How PX4 Picks a Distance Sensor

This is how EKF2 chooses, according to the PX4 1.16.2 source (`EKF2::UpdateRangeSample` in `EKF2.cpp`):

* EKF2 fuses only one distance sensor at a time. It does not switch to whichever sensor has the freshest data.
* On boot, it takes the lowest-numbered uORB `distance_sensor` instance that faces down and has published in the last 100 ms. There is no ranking by quality or range.
* It keeps that sensor and ignores the others until the chosen one has gone 1 s without new data. Then it chooses again the same way, so it can pick the sensor that just dropped out if that one comes back first in instance order.
* If no distance sensor sample has been fused for more than 1 s, EKF2 falls back to the distance in the optical flow message (`vehicle_optical_flow.distance_m`), if it has one (`EKF2::UpdateFlowSample`).

Which sensor gets the lowest instance number, and which one publishes first, can differ from boot to boot and from drone to drone. In practice the choice was not deterministic. Max thinks this explains much of the confusion, and why the same problem looked different on different Homebrews and different boots.

## Burned-Out Sensors

The wrong wiring slowly burns out the lidar and, over time, other sensors on the CAN bus such as the optical flow sensor. Worse, a lidar from a badly wired drone was found to damage other drones when plugged into them, if their own lidar was failing or had already failed.

Whether the damaged sensors can be recovered is unknown and has not been investigated. A lidar costs $400, so this is a good long-term task. Max has not soldered the original connectors back onto the cut cables: I2C wiring has to be done carefully, and a poor joint could cause new intermittent faults.

## One Problem or Two?

Unknown. Two explanations fit what was seen:

* **One problem.** The miswired lidar caused both the flicker and the Position mode instability all along, by feeding the estimator bad or switching distance data.
* **Two problems.** Turning on the sensors fixed the instability, and the flicker was a separate fault that never mattered much, or that RTK corrections later made irrelevant.

Homebrew 05 adds a third possible cause for its own crashes: see [Case Study: Homebrew 05 Hard Fault and Clipped Accelerometer](homebrew-05-hard-fault-and-clipped-accelerometer.md).

Some facts do not fit either neatly. Homebrew 07 flew perfectly before 2026-05-01 even though its lidar is wired incorrectly, and nobody knows why. Since 2026-10, Max has flown only a few Homebrews (at least 02, 03, 04, 05 and 08), all with RTK, and none of these problems has come back. Nobody has flown a correctly wired Homebrew without RTK to separate the two causes, and Max does not plan to test the miswired ones.

## Lessons

* A Homebrew that is perfect in Stabilized mode can still be bad in Position mode. Stabilized mode is for experienced pilots, but it is a good debugging tool.
* Without RTK, GPS alone is not enough for stable flight on the Homebrews. It is enough on the Freefly Astros, presumably because of their company-backed design and more expensive sensors.
* Know every sensor on the drone. The flicker stayed unexplained for months because nobody knew there were two distance sensors.
* Intermittent faults (perfect every fourth flight) are hard to debug. Save the log of every flight.

## Lidar and Optical Flow with RTK

With RTK, the lidar and optical flow are not required to hold position. Leave them on anyway: that is the [Parameters](../parameters.md) template, and it gives the estimator a fallback if RTK drops out.

Flying is slightly smoother with them off. With them on, `EKF2_RNG_CTRL` is 1 (conditional range aiding, which PX4 recommends) rather than 2, so the estimator keeps switching between using and not using the lidar for height as the drone crosses `EKF2_RNG_A_VMAX` (horizontal speed) or `EKF2_RNG_A_HMAX` (height above ground). The height limit is rarely reached, but it can be: the net is 8 m above the ground. These transitions are not bad, but they hurt the repeatability of experiments. Max turns the lidar and optical flow off for his comparative controls experiments for that reason.

If you turn them off, there is no fallback. Without RTK, the remaining sensors are not enough for stable flight and a good position hold. Your offboard code must land if the RTK fix drops below 6 (fixed). [aero_common](https://github.com/UFL-Autonomy-Park/aero_common) has a library of safety checks that includes this one; use it in any offboard code. If flying manually, watch QGC for RTK faults. Falling back from 6 (fixed) to 5 (float) is **not expected except after a crash**.

## What to Do

* Connect the lidar with its included cable on I2C 2. Do not cut the cable.
* Do not move a lidar from a badly wired drone to another drone. It can burn out other sensors on the CAN bus, such as the optical flow sensor.
* Check which Homebrews have a correctly wired lidar in [Known Issues](../known-issues.md#status-of-each-homebrew).

## Related

* [Known Issues](../known-issues.md#status-of-each-homebrew)
* [Case Study: MAVROS Link Saturation](mavros-link-saturation.md): the Homebrew 03 crash that revealed the lidar wiring problem.
* [Case Study: Homebrew 05 Hard Fault and Clipped Accelerometer](homebrew-05-hard-fault-and-clipped-accelerometer.md)
* [Parameters](../parameters.md)
