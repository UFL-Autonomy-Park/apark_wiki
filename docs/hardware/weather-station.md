---
title: Weather Station
author: Max Gardenswartz
updated: 2026-12-09
applies_to: [apark]
glance: >-
  The anemometer and barometer at the Autonomy Park, and how to read the local wind and pressure, for example when a reviewer asks for the wind in a controls experiment.
---

The Autonomy Park has an anemometer (wind) and a barometer (pressure). Both are read with the `weather_package` in the UFL-Autonomy-Park GitHub organization. Some of our repositories are private: see [GitHub Access](../start-here/access/github-access.md).

[weather_package](https://github.com/UFL-Autonomy-Park/weather_package){ .md-button }

Observer sends the wind and pressure readings to [Home Assistant](../networking/home-assistant.md). When Observer is off, Home Assistant shows no readings.

![The weather tower at the Autonomy Park: a galvanized lattice mast with the Starlink dish halfway up, the Emlid RTK base station beside the gray equipment cabinet near its base, and a wooden pole with netting to its right.](../images/hardware/weather-station-tower.jpg){ width="50%" }

*The weather tower, 2026-12-09. The anemometer and barometer are too small to see in this photo.*

The tower also holds the Starlink dish (see [Networking Equipment](../networking/networking-equipment.md)) and the Emlid RTK base station (see [RTK Setup](rtk-setup.md)).

## Anemometer and Barometer

The anemometer and barometer are on the tower. Whether they are one unit or two, and their make and model, are *Unknown*{ .unknown }.

They are connected to the network through a Moxa NPort 5150A, a serial-to-network adapter. The NPort does not measure anything itself. It has a web portal at its IP. For IPs, see [IP Reservations](../networking/ip-reservations.md).

!!! warning "Only One Connection at a Time"
    A second connection is blocked. The NPort allows only one connection at a time.
