---
title: IP Reservations
author: Max Gardenswartz
updated: 2026-11-30
status: active
applies_to: [apark, indoor-lab]
glance: >-
  Every device on the Autonomy Park and Indoor Lab networks has a reserved IP address. The addresses are not published on the wiki; the sheets below have them. To reserve a new one, use the UniFi network console.
---

The IP addresses are not published on the wiki. Using a robot needs a username and password as well, and we do not publish those.

!!! note "Two Separate Networks"
    The Autonomy Park and the Indoor Lab each have their own network, and both use the 192.168.1.x range. The same address can mean a different device in each.

[Autonomy Park IP Reservations Sheet](https://docs.google.com/spreadsheets/d/1W-tthcp7qOtlQivfZ_P0GmgYRHZSLdPHRi6zIAMIv2E/edit?gid=0#gid=0){ .md-button }
[Indoor Lab IP Reservations Sheet](https://docs.google.com/spreadsheets/d/1ZuFLgsG63ELsx-MnC-eH_EBLrfeok6m8FK2F_tgQlUs/edit?gid=0#gid=0){ .md-button }

To get access to the lists, see [Contacts](../../start-here/essentials/contacts.md).

## Reserving a Static IP Address

Every device on the Autonomy Park and Indoor Lab networks should have a fixed IP address, listed on its lab's sheet above. Both labs have UniFi (Ubiquiti) Wi-Fi systems, managed in the UniFi network console. On each network, the router (gateway) login portal is at `192.168.1.1`. To get access to it, see [Contacts](../../start-here/essentials/contacts.md).

!!! note "Netplan Is Indoor Lab Only"
    The Autonomy Park does not use netplan files. The Indoor Lab computers also need them: see [Netplan Files (Indoor Lab)](../indoor-lab/netplan-files-indoor-lab.md).

!!! warning "Jetsons: Set the IP Before the Hostname"
    Set a Jetson's IP address before you change its hostname.

### Steps

1. Log in to the UniFi network console.
2. Go to **Client Devices**.
3. Find the device whose IP address you want to fix, and select it.
4. In the panel on the right, check **Fixed IP Address**.
5. Enter a valid local IP address that is not already reserved. UniFi will show you a warning.
6. Add the device to the reservation sheet for its lab (the buttons at the top of this page).
