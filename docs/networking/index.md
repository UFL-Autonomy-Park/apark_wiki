---
title: Networking
author: Max Gardenswartz
updated: 2026-12-08
applies_to: [apark, indoor-lab]
hide:
  - toc
glance: >-
  Each facility has its own network. The Autonomy Park's gets its Internet from Starlink; the Indoor Lab's has no Internet.
---

## Guides

<div class="card-grid card-grid--icons card-grid--compact" markdown>

<div class="pic-card" markdown>

[![A drawing of a "Reserved" sign on a stand.](../images/networking/ip-reservations.jpg){ .off-glb }](both-labs/ip-reservations.md)

**IP Reservations**

<span class="place-tag place-tag--apark">Autonomy Park</span> <span class="place-tag place-tag--indoor-lab">Indoor Lab</span>

</div>

<div class="pic-card" markdown>

[![A drawing of a black stopwatch reading 00:15:30.](../images/networking/chrony-time-sync.jpg){ .off-glb }](autonomy-park/chrony-time-sync.md)

**Chrony Time Sync**

<span class="place-tag place-tag--apark">Autonomy Park</span>

</div>

<div class="pic-card" markdown>

[![The ZeroTier logo: an orange square with a white symbol, beside the word ZeroTier.](../images/networking/zerotier-logo.jpg){ .off-glb }](autonomy-park/zerotier-vpn-install.md)

**ZeroTier VPN Install**

<span class="place-tag place-tag--apark">Autonomy Park</span>

</div>

<div class="pic-card" markdown>

[![A drawing of a blue database stack with a circular arrow.](../images/networking/file-backup-server.jpg){ .off-glb }](autonomy-park/file-backup-server.md)

**File Backup Server**

<span class="place-tag place-tag--apark">Autonomy Park</span>

</div>

<div class="pic-card" markdown>

[![The Home Assistant logo: a white branching circuit inside a light-blue house shape.](../images/networking/home-assistant-logo.png){ .off-glb }](autonomy-park/home-assistant.md)

**Home Assistant**

<span class="place-tag place-tag--apark">Autonomy Park</span>

</div>

<div class="pic-card" markdown>

[![A drawing of two GNSS receivers on poles, linked through a cloud.](../images/networking/ntrip-caster.jpg){ .off-glb }](autonomy-park/ntrip-caster-for-rtk-on-quadcopters.md)

**NTRIP Caster for RTK on Quadcopters**

<span class="place-tag place-tag--apark">Autonomy Park</span>

</div>

</div>

<div class="diagram-row" markdown>

<div markdown>

## Autonomy Park

[![Plan of the Autonomy Park: Starlink feeds the gateway in the main shed; the gateway and the main switch connect Wi-Fi access points in both sheds and at two corners of the netted flight area, where the robots join over Wi-Fi.](../images/networking/autonomy-park-network.svg){ .off-glb }](both-labs/networking-equipment.md)

</div>

<div markdown>

## Indoor Lab

[![Plan of the Indoor Lab: four desktop computers along the east wall, three Ubuntu and one Windows, all wired to one router and access point with no Internet; robots join that router over Wi-Fi, and the Ubuntu computers also reach the Internet over eduroam.](../images/networking/indoor-lab-network.svg){ .off-glb }](indoor-lab/netplan-files-indoor-lab.md)

</div>

</div>
