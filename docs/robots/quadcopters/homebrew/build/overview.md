---
title: Overview
author: Max Gardenswartz
updated: 2026-12-07
status: draft
status_note: Updated by Mingyuan.
applies_to: [apark]
glance: >-
  How the Homebrews were built, and the build guides that are kept as reference. This page is waiting for Mingyuan Gao.
---


The Homebrews are already built. The pages in this section are kept as reference, in case a Homebrew has to be rebuilt or repaired. The [Motor Soldering Guide](motor-soldering-guide.md) includes the soldering safety rules and tools; read it before the other soldering guides.

## Overview

### Airframe and Structure

- The airframe is developed based on Tarot XS690, there are 5 boxes in the indoor lab for spare parts.
- Custom 3D-printed components can be found [here](https://github.com/UFL-Autonomy-Park/common_CAD/tree/main/homebrew_components)

### Wiring Diagram

- Below is a high level overview of all the electrical connection happening onboard.

![Homebrew Wiring](../../../../images/homebrew/Homebrew_wiring.png){ width="300" }

---

### Table of Sensors

| Sensor | Measurement or estimator role |
| --- | --- |
| Accelerometers and gyroscopes | Specific force and angular rates |
| Magnetometer and barometers | Heading reference and pressure-based height |
| Here4 GNSS | Satellite position with RTK capability |
| HereFlow | Apparent ground motion |
| LW20/C downward lidar | Range to the surface below the aircraft |

---

### Flight Control and computing

- Below is how Cubepilot middleware communicates with Jetson

![Data flow](../../../../images/homebrew/computing_flow.png){width="300"}

## Pages

| Page | What it covers |
|---|---|
| [Motor Soldering Guide](motor-soldering-guide.md) | Solder male connectors to the motor wires |
| [ESC Soldering Guide](esc-soldering-guide.md) | Solder female connectors to an ESC |
| [ESC to PDB Soldering](esc-to-pdb-soldering.md) | Mount the power distribution board and solder the ESC wires to it |
| [Finish Soldering the PDB](finish-soldering-the-pdb.md) | Solder the remaining components onto the PDB |
| [Accessory Wires Overview](accessory-wires-overview.md) | Which accessory wires work out of the box and which need modification |
| [Arm-Motor Subassembly Instructions](arm-motor-subassembly-instructions.md) | Assemble one arm and motor |
