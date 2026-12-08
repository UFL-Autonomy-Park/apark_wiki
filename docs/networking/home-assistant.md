---
title: Home Assistant
author: Max Gardenswartz
updated: 2026-12-08
applies_to: [apark]
glance: >-
  Home Assistant is the Autonomy Park's status dashboard: the NAS, the computers, the UPSs, the security cameras and the weather station on one screen. It runs only on the Park network.
---

Home Assistant shows whether the Autonomy Park's equipment is up. It runs as an app (a container) on the TrueNAS NAS, and it is local-only: it has no cloud connection, so it opens only from the Park network or through [ZeroTier](zerotier-vpn-install.md).

[Open Home Assistant](http://192.168.1.32:30027){ .md-button }

The Autonomy Park computer also has a Home Assistant bookmark in Chrome. To get a login, see [Contacts](../start-here/contacts.md).

![The Home Assistant dashboard: six computers marked Connected, wind speed and air pressure, the weather forecast, the TrueNAS uptime, CPU, free disk and RAM, the Superman UPS load and battery, and a Climate card that reads "Entity not found".](../images/networking/home-assistant.jpg){ width="60%" }

*The Home Assistant dashboard, 2026-12-08.*

## What Works

| Item | What Home Assistant Shows | Connected Through | Status | Last Updated |
|---|---|---|---|---|
| NAS | Pool and boot-pool health, disk temperatures, CPU, RAM, free space, uptime, file-sharing services, its apps | TrueNAS integration (installed through HACS) | ✅ Works | 2026-12-08 |
| Computers | Connected or not, for Atlas, Observer, Superman, Discovery, Workstation and the Lorex NVR | Ping | ✅ Works. A computer that is switched off shows as not connected | 2026-12-08 |
| UPSs | Status, battery charge and load of two UPSs | Network UPS Tools (NUT) | ✅ Works | 2026-12-08 |
| Security cameras | Live pictures from NVR channels 1–4, 7–9 and 11–16. Channels 5, 6 and 10 have no camera | Generic Camera, from the [Lorex NVR](../hardware/security-cameras.md) | ✅ Works | 2026-12-08 |
| Weather station | Wind speed, wind direction and air pressure from the [anemometer and barometer](../hardware/weather-station.md) | MQTT, through the Mosquitto app on the NAS | ✅ Works while Observer is on. Observer sends the readings to Home Assistant, so they stop when Observer is off | 2026-12-08 |
| Weather forecast | Forecast, temperature and humidity at the Park | Met.no | ✅ Works | 2026-12-08 |

## What Does Not Work

| Item | Status | Last Updated |
|---|---|---|
| GE air conditioner | ❌ The GE Home (SmartHQ) integration does not load on Home Assistant 2026.10, so it was removed. The air conditioner itself works; use the SmartHQ app or its own controls. Not being fixed. The dashboard's Climate card reads "Entity not found" | 2026-12-08 |
| UniFi network equipment | Removed on purpose. Manage the access points and switches in the UniFi network console (see [IP Reservations](ip-reservations.md)) | 2026-12-08 |

!!! note "No Automatic Backups"
    Home Assistant does not back up its own settings automatically. This is on purpose.

## Versions

* **Home Assistant:** 2026.10.2, installed as a container (the TrueNAS Home Assistant app).
* **The NAS:** TrueNAS Scale 24.10 (ElectricEel). See [Computing Hardware](../hardware/computing-hardware.md).
