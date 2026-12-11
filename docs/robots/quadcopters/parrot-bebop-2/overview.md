---
title: Overview
author: "Max Gardenswartz"
updated: 2026-12-03
status: active
applies_to: [indoor-lab]
glance: >-
  The Indoor Lab has 20 Parrot Bebop 2 drones. Check Known Issues for the condition of each one, then follow the set-up steps here before you fly.
---

![A white and black Parrot Bebop 2 quadcopter seen from the front, with its camera lens facing the viewer.](../../../images/parrot-bebop-2/parrot-bebop-2.jpg){ width="40%" }

*The Parrot Bebop 2 (Parrot product image).*

## Mocap and Autonomy Video

<iframe width="560" height="315" src="https://www.youtube.com/embed/2qiJW6F9iWw" title="Bebop mocap and autonomy setup" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

How to set up motion capture in the Indoor Lab and run offboard autonomy on the Bebops with the `bebop_common` stack.

The Bebops fly in the Indoor Lab. The Bebop fleet is to be replaced.

## Manual

[Parrot Bebop 2 Manual](parrot-bebop-2-manual.pdf){ .md-button download="parrot-bebop-2-manual.pdf" }

## Known Issues

Read [Known Issues](known-issues.md) before you fly: it has the condition of each Bebop and a propeller problem you must know about.

[Known Issues](known-issues.md){ .md-button }

Battery status is on [Batteries](batteries.md). The addresses are on [IP Reservations](../../../networking/both-labs/ip-reservations.md).

## Set Up

1. Check the [Known Issues](known-issues.md), and pick a Bebop marked ready to fly.
2. Grab a battery, and insert it into the Bebop. Check the [Batteries](batteries.md) page first.
3. Double press the button on the rear until the LED turns on. It chirps and whirrs to show it is starting up.
4. Make sure the propellers are tight, using the propeller tool below.
5. Check that each propeller is on the correct motor. Nothing stops you from putting the wrong propellers on the wrong motors, so watch the [video](#mocap-and-autonomy-video) at the top of this page for details.
6. Inspect the arms for bending.
7. Use hot glue to attach a motion capture marker, or pick a Bebop that already has one.

### Propeller Tool

![A black rubber piece with three round holes around a central socket, one view of the Bebop 2 propeller tool.](../../../images/parrot-bebop-2/bebop-propeller-tool-1.jpg){ width="30%" }

*The Bebop 2 propeller tool, seen from the open end (Parrot product image).*

![A black tapered rubber piece with the Parrot name on its flat end, another view of the Bebop 2 propeller tool.](../../../images/parrot-bebop-2/bebop-propeller-tool-2.jpg){ width="30%" }

*The Bebop 2 propeller tool, seen from the side (Parrot product image).*

## Next

To run code on a Bebop, see [Autonomy](autonomy.md).
