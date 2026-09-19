---
type: rss-capture
created: 2026-09-14
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://bensimms.moe/reverse-engineering-scooter/
published: "Thu, 10 Sep 2026 03:32:04 +0000"
---

# Reverse engineering my e-scooter and rewriting the firmware in Rust

> Nguồn: https://bensimms.moe/reverse-engineering-scooter/ · 📅 Thu, 10 Sep 2026 03:32:04 +0000

.. / reverse-engineering-scooter 
 Published on 2026-08-09 
 By Ben 
 Reverse engineering my e-scooter and rewriting the firmware in rust 
 I reverse engineered the hardware and firmware of my Egret GT E-Scooter. I describe how I got in, analysed communication between components, and reverse engineered firmware. I speak about writing custom firmware for the display unit. 
 
 
 Introduction 
 Last year, I bought myself an Egret GT . It’s an e-scooter that touts a range of 100km and has very large tyres which makes driving it quite comfortable. To make sure you know that it’s a high-end e-scooter, it comes with a 320x480 LCD display used as a HUD, on which the speed, driving mode, battery level and range are displayed. 
 Now because I have to break tinker with everything I own, I eventually decided to start figuring out how this thing worked. I can’t remember exactly why, but it was possibly due to the fact that holding the ‘down’ button on the keypad while powering the scooter would cause it to enter a firmware update mode. If you clicked a button to exit this menu, you would enter the normal ‘driving’ mode, and would be able to use the scooter without entering the PIN. While I always secure the scooter with a reasonably good lock, this still irked me a bit. 
 The first thing I started on was the mobile app, which allows you to unlock the scooter remotely, change a few settings, and view the battery level. I won’t bore you with the process, but what I found from skimming through the bluetooth handlers of the app was the following: 
 The scooter can perform firmware updates over bluetooth, and seemingly there exists a few different places a firmware update can go (display, controller, button panel). 
 Some metrics which are not shown in the app or on the scooter are transmitted over bluetooth, such as the time spent in each driving mode, device temperature, motor current, battery voltage, battery charging history. Details such as the total driving time, odometer, and charge history are transmitted to the manufacturer and stored attached to the scooter’s ID, this behaviour is not clearly mentioned in the app :))))))) 
 The scooter doesn’t know its Vehicle Identification Number until the app connects and sets it. If you set this using a bluetooth debug app yourself, the Egret app can be spoofed to think the scooter is a different model. I tried to spoof the VIN of the 45km/h model of the scooter to see if the speed limit was implemented with such a simple check, but this didn’t work. 
 Eventually I became bored at playing with the bluetooth interface and turned to the USB-C port on the display. The manufacturer states that this is just for charging phones, and after some testing with different devices I did conclude that if the data pins were connected, the display unit wouldn’t act as either a USB host or device. But I knew better, and ordered a USB-C breakout board. When this arrived, I plugged it in and probed each pin with an oscilloscope. To my surprise, two of the USB-C pins were being used as a CAN bus (which smells horribly noncompliant). 
 CAN Bus sniffing 
 
 Figure 1: An oscilloscope attached to the CAN bus of the scooter, decoding messages. To sniff this can traffic, I threw together an abomination (pictured in Figure 2 ) using an ESP32-C6, a SN65HVD230, and a MCP2515 ^0 . 
 
 
 Figure 2: The device I put together a quick program which initialised the CAN peripherals and logged every can message. Then I plugged my CAN logger into the scooter and recorded the messages during startup: 
 
 1 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 2 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, 16, c, 0, 0] 
 
 3 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 4 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 5 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, 16, c, 0, 0] 
 
 6 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 7 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 8 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 9 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 10 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 11 
 
 CAN_FRAME:1025,false,[73, bd, 0, 0, 3, c, 0, 0] 
 
 12 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 13 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 14 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 15 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 16 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 17 
 
 CAN_FRAME:1025,false,[73, bd, 0, 0, 3, c, 0, 0] 
 
 18 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 19 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 20 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 21 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 22 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 23 
 
 CAN_FRAME:1025,false,[72, bd, 0, 0, ef, b, 0, 0] 
 
 24 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 25 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 26 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 27 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 28 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 29 
 
 CAN_FRAME:1025,false,[72, bd, 0, 0, ef, b, 0, 0] 
 
 30 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 31 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 32 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 33 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 34 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 35 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e9, b, 0, 0] 
 
 36 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 37 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 38 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 39 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 40 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 41 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e9, b, 0, 0] 
 
 42 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 43 
 
 CAN_FRAME:774,false,[55, 0, 0, 0, 2, 0, 0, 0] 
 
 44 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 45 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 46 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 47 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 48 
 
 CAN_FRAME:494,false,[60, 0, 0, 0, 0, 0, 0, 0] 
 
 49 
 
 CAN_FRAME:495,false,[4c, 44, 2e, 43, 52, 2e, 53, 38] 
 
 50 
 
 CAN_FRAME:495,false,[30, 37, 2e, 43, 2e, 32, 2e, 31] 
 
 51 
 
 CAN_FRAME:495,false,[45, 47, 2e, 32, 2e, 32, 2e, 31] 
 
 52 
 
 CAN_FRAME:495,false,[31, 0, 0, 0, 0, 0, 0, 0] 
 
 53 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 54 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 55 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 56 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 57 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 58 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 59 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 60 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 61 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 62 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 63 
 
 CAN_FRAME:1856,true,[4b, 0] 
 
 64 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 65 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e4, b, 0, 0] 
 
 66 
 
 CAN_FRAME:1857,true,[4b, 0, 0, 0, 69, 99, 52, 42] 
 
 67 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 68 
 
 CAN_FRAME:1860,true,[1] 
 
 69 
 
 CAN_FRAME:1861,true,[1, 15, 57, 20, 50, 59, 54, 34] 
 
 70 
 
 CAN_FRAME:774,false,[54, 0, 0, 0, 2, 0, 0, 0] 
 
 71 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 2] 
 
 72 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, ff, 1f] 
 
 73 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 74 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 
 
 
 
 1 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 2 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, 16, c, 0, 0] 
 
 3 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 4 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 5 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, 16, c, 0, 0] 
 
 6 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 7 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 8 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 9 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 10 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 11 
 
 CAN_FRAME:1025,false,[73, bd, 0, 0, 3, c, 0, 0] 
 
 12 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 13 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 14 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 15 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 16 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 17 
 
 CAN_FRAME:1025,false,[73, bd, 0, 0, 3, c, 0, 0] 
 
 18 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 19 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 20 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 21 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 22 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 23 
 
 CAN_FRAME:1025,false,[72, bd, 0, 0, ef, b, 0, 0] 
 
 24 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 25 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 26 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 27 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 28 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 29 
 
 CAN_FRAME:1025,false,[72, bd, 0, 0, ef, b, 0, 0] 
 
 30 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 31 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 32 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 33 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 34 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 35 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e9, b, 0, 0] 
 
 36 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 37 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 38 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 39 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 40 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 41 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e9, b, 0, 0] 
 
 42 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 43 
 
 CAN_FRAME:774,false,[55, 0, 0, 0, 2, 0, 0, 0] 
 
 44 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 0] 
 
 45 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, 21, 0] 
 
 46 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 47 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 48 
 
 CAN_FRAME:494,false,[60, 0, 0, 0, 0, 0, 0, 0] 
 
 49 
 
 CAN_FRAME:495,false,[4c, 44, 2e, 43, 52, 2e, 53, 38] 
 
 50 
 
 CAN_FRAME:495,false,[30, 37, 2e, 43, 2e, 32, 2e, 31] 
 
 51 
 
 CAN_FRAME:495,false,[45, 47, 2e, 32, 2e, 32, 2e, 31] 
 
 52 
 
 CAN_FRAME:495,false,[31, 0, 0, 0, 0, 0, 0, 0] 
 
 53 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 54 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 55 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 56 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 57 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 58 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 59 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 60 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 61 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 62 
 
 CAN_FRAME:495,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 63 
 
 CAN_FRAME:1856,true,[4b, 0] 
 
 64 
 
 CAN_FRAME:1024,false,[0, 40, 87, 4, 0, 0, 0, 0] 
 
 65 
 
 CAN_FRAME:1025,false,[74, bd, 0, 0, e4, b, 0, 0] 
 
 66 
 
 CAN_FRAME:1857,true,[4b, 0, 0, 0, 69, 99, 52, 42] 
 
 67 
 
 CAN_FRAME:1028,false,[20, 4e, 0, 0, 1, 0, b9, b] 
 
 68 
 
 CAN_FRAME:1860,true,[1] 
 
 69 
 
 CAN_FRAME:1861,true,[1, 15, 57, 20, 50, 59, 54, 34] 
 
 70 
 
 CAN_FRAME:774,false,[54, 0, 0, 0, 2, 0, 0, 0] 
 
 71 
 
 CAN_FRAME:513,false,[0, 0, 0, 0, 2] 
 
 72 
 
 CAN_FRAME:515,false,[0, 0, 0, 0, 0, 0, ff, 1f] 
 
 73 
 
 CAN_FRAME:528,false,[0, 0, 0, 0, 0, 0, 0, 0] 
 
 74 
 
 CAN_FRAME:768,false,[0, 5a, 64, 5a, 64, 0, 0, 0] 
 
 
 
 
 
 The CAN bus proved to be quite noisy, so to figure out what was going on I built a small tool using egui to show a plot of can messages against time. By plotting each can message as a dot with the y-axis as the can message ID, it becomes very easy to identify which messages are commands, responses, and periodic data. 
 
 Unfortunately at this point I still didn’t have a good idea which purpose each message had. But by sniffing the bus while running the scooter, I was able to quickly figure out which messages were used in communicating the throttle, driving mode, and motor speed: 
 0x300: Sent by the display to the controller. Contains the current driving mode (walk, eco, drive, sport), whether the headlight is on, and in walk mode contains a counter in the last nibble. Sending a message where the fourth byte is a5 instead of the usual 5a causes the controller to reset. 
 
 An example is which decodes to: 
 Driving mode Walk ( 0x00_90 ) 
 Headlight Operating ( 0x64 ) 
 Walk counter 0 
 
 0x306: Sent by the display to the controller. Contains the throttle position, the blinker lights, and the speed limit of the scooter. The speed limit has no effect on the standard GT controller, but on the GTS it sets the speed limit to 25, 35, or 45km/h. For some reason the throttle level is transmitted as a 9 bit unsigned integer with the MSB being the first bit of the second byte. 
 
 An example is which decodes to: 
 Throttle 511 
 Left blinker true 
 Right blinker false 
 Speed limit 25km/h ( 0 ) 
 
 0x201: Contains motor speed, and some status flags. 
 
 An example is which decodes to: 
 Motor speed 1031 
 Walk mode false 
 Headlight on false 
 Brake light on true 
 
 In the end, I documented all of the CAN messages: here . 
 At this point I was now able to do some amusing stuff, like controlling the scooter’s motor remotely, but this isn’t very practical or interesting. This project kind of stalled at this point as I had no access to the firmware and therefore there was little more I could do. A few months later I noticed that it was possible to buy replacement motor controller and display units online. I couldn’t resist the opportunity, so I ordered replacements of both. 
 Teardowns and firmware extraction 
 The first component I tore down was the controller. This was particularly difficult as the rear plate was secured very tightly with crosshead screws, of which the heads of two stripped immediately, requiring me to dremel a slot. The device was also filled with some type of potting compound, but very thankfully the compound was actually quite soft and could easily be scraped away. 
 
 
 
 
 After removing the potting compound, I was presented with quite the gift: None of the active components had had their markings etched away, and there was a row of four pads on the back side of the board. The MCU was marked with APM32E103xCxE (a STM32F103 clone), therefore these pins are very likely the SWD port. By using OpenOCD ^1 I was able to dump the flash and the RAM ^2 contents shortly after boot. 
 
 
 With the firmw
