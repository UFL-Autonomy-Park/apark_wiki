---
title: "Case Study: Position Mode Instability and Lidar Wiring"
author: Max Gardenswartz
updated: 2026-12-10
status: active
applies_to: [apark]
glance: >-
  Through the 2025-2026 school year, many Homebrews flew well in Stabilized mode but drifted, twitched or crashed in Position mode. Sensor settings and a miswired lidar were behind it, and the bad wiring still burns out sensors.
---

--8<-- "lidar-wiring-danger.md"

!!! note "Written From Memory"
    This page comes from flight notes, a few PX4 logs, and Max's memory, not from a full log analysis. Not every Homebrew was retested after each change, because flying 20 Homebrews for every change was not practical.

## The Short Version

* Position mode instability went away after the lidar and optical flow were turned on in PX4, on 2026-05-01.
* Separately, the lidar on half of the Homebrews was wired with a custom connector. This made the distance reading flicker, may have disturbed PX4's position estimate, and slowly burns out the lidar and other CAN sensors. Wiring the lidar with its included cable on I2C 2 stopped the flicker.
* Since 2026-10, the Homebrews fly with RTK corrections, and with RTK they hold position without the lidar or optical flow.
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
| 2026-01-30 | 05 | Flew repeatedly, with and without restarting. | About every fourth flight was perfect. A front flip in Position mode broke the GPS antenna; the cause was a hard fault of unknown origin. |
| 2026-01-30 | 08 | Flew in Position mode with a bad fix. | Twitched and crashed after 12 seconds. |
| 2026-02-06 | 11 | Tested the vibration hypothesis: remounted the canopy so it does not touch the flight controller, then recalibrated all sensors. | Stabilized was fine. Altitude mode could not hold altitude, and Position mode could not hold position. It twitched a few seconds in and broke a landing gear while about 1 m off the ground. |

On Homebrew 11, the PX4 log suggested a lidar problem: the lidar measurement was never used for anything. The task that followed was to replace the lidar.

Homebrews 03 and 06 gave more clues on 2026-02-06. Neither climbed when flown over a hill, which suggests the height estimate relied on the barometer only. Both also showed "height estimate unstable" errors on some (but not all) boots, and Homebrew 03 reported the distance sensor's bottom-valid flag as always 0.

## The Homebrew 05 Crash

On 2026-01-31, Homebrew 05 crashed during a manual flight in Position mode. It drifted massively without any command and moved in a random "toilet bowling" pattern. Max attributes this crash mostly to the lidar problems described below.

<figure markdown="span">
  <video src="../../../../../videos/homebrew-05-crash-2026-01-31.mp4" autoplay loop muted playsinline controls width="100%"></video>
  <figcaption>Homebrew 05 crash, 2026-01-31: manual flight in Position mode with uncommanded drift and toilet bowling.</figcaption>
</figure>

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

The cause came to light after the [Homebrew 03 crash into the net](mavros-link-saturation.md) on 2026-10-09. That crash had nothing to do with the lidar, but the PX4 logs showed that Homebrew 03's lidar and optical flow had stopped working after the drone sat unused for two days: both worked on its successful flight on 2026-10-07 and had failed before the crash. Investigating that led to the wiring.

* **The connector.** During the build, the lidar cable on half of the Homebrews was cut and re-terminated to fit the CAN extender (or sometimes I2C), instead of using the cable included in the lidar's box. The [status table](../known-issues.md#status-of-each-homebrew) shows which Homebrews.
* **Two distance sensors.** The optical flow sensor has its own distance sensor, which Max did not know about. When the battery was connected, the optical flow sensor could publish over CAN, and because of the lidar's wiring the two readings clashed. The 0 was one sensor's reading muting the other; which one muted which is *Unknown*{ .unknown }, and it may have varied.
* **Why simple tests did not show it.** The two sensors sit very close together on the drone, so lifting the drone or moving a finger under it changes both readings at once. PX4 also switches to another distance sensor if the current one's data is stale or invalid for more than 1.0 second, and a lidar that burned out simply disappeared, leaving the other sensor.
* **The fix.** Max rewired Homebrew 05's lidar with its included cable on I2C 2, not the CAN extender. The flicker was completely gone. This was tested on Homebrew 05 only.

Afterward, `UAVCAN_SUB_RNG` was set to 0 in the [Parameters](../parameters.md) template, so the optical flow sensor's distance reading can never be used by mistake. Its range is short (*Unknown*{ .unknown } exactly), and the lidar, an LW20/c, is the sensor that was meant to be used all along.

## Burned-Out Sensors

The wrong wiring slowly burns out the lidar and, over time, other sensors on the CAN bus such as the optical flow sensor. Worse, a lidar from a badly wired drone was found to damage other drones when plugged into them, if their own lidar was failing or had already failed.

Whether the damaged sensors can be recovered is unknown and has not been investigated. A lidar costs $400, so this is a good long-term task. Max has not soldered the original connectors back onto the cut cables: I2C wiring has to be done carefully, and a poor joint could cause new intermittent faults.

## One Problem or Two?

Unknown. Two explanations fit what was seen:

* **One problem.** The miswired lidar caused both the flicker and the Position mode instability all along, by feeding the estimator bad or switching distance data.
* **Two problems.** Turning on the sensors fixed the instability, and the flicker was a separate fault that never mattered much, or that RTK corrections later made irrelevant.

Some facts do not fit either neatly. Homebrew 07 flew perfectly before 2026-05-01 even though its lidar is wired incorrectly, and nobody knows why. Since 2026-10, Max has flown only a few Homebrews (at least 02, 03, 04, 05 and 08), all with RTK, and none of these problems has come back. Nobody has flown a correctly wired Homebrew without RTK to separate the two causes, and Max does not plan to test the miswired ones.

## The Clipped Accelerometer on Homebrew 05

Homebrew 05 has one more, unrelated fault. During the 2025-2026 school year it had a hard fault, and the cause was never found. One of the three accelerometers in its CubePilot Blue flight controller is now permanently clipped in the upward direction; whether this caused the hard fault or resulted from it is unknown.

Max found the clipping in the drone's PX4 log. It also shows up in two other ways:

* PX4 reports accelerometer errors on some boots but not others, because the two good accelerometers usually outvote the bad one.
* Accelerometer calibration in QGC (holding the drone in six poses) always fails with a general error on the upside-down pose, in whatever order the poses are done.

Homebrew 05 is retired. Nothing else is known to be wrong with it. Its carrier board is likely fine, so replacing the Cube should make it flyable again.

## Lessons

* A Homebrew that is perfect in Stabilized mode can still be bad in Position mode. Stabilized mode is for experienced pilots, but it is a good debugging tool.
* Without RTK, GPS alone is not enough for stable flight on the Homebrews. It is enough on the Freefly Astros, presumably because of their company-backed design and more expensive sensors.
* With RTK, the lidar and optical flow are not required, and they even make PX4's setpoint tracking and position hold very slightly worse. Max recommends keeping them off. Your offboard code must then land if the RTK fix drops below 6 (full fix), because there is no other fallback. If flying manually, watch QGC for RTK faults. Falling back from 6 (fixed) to 5 (float) is **not expected except after a crash**.
* Know every sensor on the drone. The flicker stayed unexplained for months because nobody knew there were two distance sensors.
* Intermittent faults (perfect every fourth flight) are hard to debug. Save the log of every flight.

## What to Do

* Connect the lidar with its included cable on I2C 2. Do not cut the cable.
* Do not move a lidar from a badly wired drone to another drone. It can burn out other sensors on the CAN bus, such as the optical flow sensor.
* Check which Homebrews have a correctly wired lidar in [Known Issues](../known-issues.md#status-of-each-homebrew).

## Related

* [Known Issues](../known-issues.md#status-of-each-homebrew)
* [Case Study: MAVROS Link Saturation](mavros-link-saturation.md): the Homebrew 03 crash that revealed the lidar wiring problem.
* [Parameters](../parameters.md)
