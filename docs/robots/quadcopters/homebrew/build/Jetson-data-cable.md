---
title: Jetson USB to TELEM Cable
author: "Mingyuan (Damian) Gao"
updated: 2026-12-07
applies_to: [apark]
glance: >-
  Remove the Original FTDI connector and leave the power (red) cable alone. Solder the other 5 cables to pre-crimped wires, then apply head shrinks and connect to a 6 pin connector.
---

## Prepare the Cable

Get an FTDI cable and remove the connector along with most of the cable. A reference length after the cut can be found below.

![Ingredient](../../../../images/homebrew/jetson_cables/Jetson_Data_1.jpg){ align="center" width="50%" }
![Check length](../../../../images/homebrew/jetson_cables/Jetson_Data_2.jpg){ align="center" width="50%" }

## Strip insulations

Use any wire stripper to remove insulation on the leads, use the appropriate size to avoid pulling off metal strands along with the rubber.

![Strip insulation 1](../../../../images/homebrew/jetson_cables/Jetson_Data_3.jpg){ align="center" width="50%" }
![Strip insulation 2](../../../../images/homebrew/jetson_cables/Jetson_Data_4.jpg){ align="center" width="50%" }
![Exposed Wires 3](../../../../images/homebrew/jetson_cables/Jetson_Data_5.jpg){ align="center" width="50%" }

## Trick for thin wires

Twist the strands on each cable, bend them backward to a hook shape, then hook them together.
![Hooked wires](../../../../images/homebrew/jetson_cables/skinny_wire_trick.jpg)


## Solder

!!! note "Be patient"
    These wires are thin and finicky.

Use a conical solder tip at 750&deg F. As usual, apply a bit of solder flux then feed solder tin at the connection. Wait till the tin cools and inspect. Color code: Black-Black, Yellow-Yellow, Green-Green, **White-Orange**, **Purple-Brown**
!!! note "Do not press the wires into the connector before soldering"
    Doing so will limit the space the wires could go and make your experience worse.

![Soldering](../../../../images/homebrew/jetson_cables/Jetson_Data_6.jpg){ align="center" width="50%" }

## Apply Heat Shrink Tubing

Slide the 2.0 mm diameter heat shrink tubes over to completely cover the solder joint. Use a heat gun to shrink the tubing until it is snug and secure. You can also slide another bigger tube over for extra protection.

![Heat Shrink](../../../../images/homebrew/jetson_cables/Jetson_Data_7.jpg){ align="center" width="50%" }

## Connect wires to connector

Press the metal tips on the wires into the 6 pin connector exactly the order shown in the picture below.

![Connector](../../../../images/homebrew/jetson_cables/Jetson_Data_8.jpg){ align="center" width="50%" }

## Finished Cables

Shown below is a power cable and a data cable for the Jetson

![Cables](../../../../images/homebrew/jetson_cables/Jetson_cables.jpg){ align="center" width="50%" }
