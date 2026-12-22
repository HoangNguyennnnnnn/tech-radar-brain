---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/HuskerMinion/techo5
---

# HuskerMinion/techo5

> Nguồn: https://github.com/HuskerMinion/techo5

Open firmware for the Echo Show 5, 1st and 2nd gen: Alpine Linux instead of Android, no Alexa. A local Home Assistant voice satellite with its own touch screen, on-device wake word, SSH and A/B over-the-air updates. 

Your Echo, rebuilt. Linux inside, Home Assistant in charge, no Amazon cloud. 

What it does · Devices · Install · What's new · Screenshots · Stock vs TECHO5 · Credits 
TECHO5 turns Amazon Echos and a few other smart displays into fast, private Home Assistant devices. It replaces Fire OS and Alexa with a small Alpine Linux system and one program that runs the whole device. Your voice goes to your own Home Assistant, not to Amazon. 
It started on the Echo Show 5, which is where the name comes from (Tech Echo 5). It now runs on Echo Shows, Dots, the Spot and more. See Supported devices . 
No unlock needed: TECHO5 Panel is an Android app with the same software inside, for the Meta Portal and Android tablets. 
It's a hobby project, not a product. Keep your backups and expect a few rough edges. 😃 

What it does 
A Home Assistant voice satellite. Two wake words at once, each with its own assistant. Eleven words come with it, including Alexa, Okay Nabu and Hey Jarvis, or train your own. Say "stop" with no wake word to stop an alarm or the music. ( Voice ) 
No Amazon. No Alexa, no Amazon account, no Amazon cloud. Voice and control keep working with the internet down, as long as your Home Assistant pipeline is local. 
A useful screen. Clock and weather, now playing with cover art and lyrics, your Home Assistant dashboards, cameras, a calendar, timers and alarms, rain radar and weather alerts. 13 themes, 16 clock styles and 15 languages. 
Music. Music Assistant (Sendspin), AirPlay 2, Spotify Connect, DLNA, Bluetooth and internet radio. Plus sleep sounds made on the device. ( Music ) 
Your photos behind the clock or as a screensaver, from Home Assistant, Immich or the device itself. ( Photos ) 
Alarms that ring on their own , even with Home Assistant down, with an optional sunrise on the screen before the sound. 
The whole house. Announcements, calls between devices, Drop In if you want it, and only the nearest device answering a wake word. Works device to device, even with Home Assistant down. ( Calls ) 
Phone calls through your own SIP provider. ( Phone ) 
A camera you control , as a Home Assistant camera that's off unless something is watching. 
Add-ons from a signed catalog on the setup page, or your own. ( Add-ons ) 
Safe updates. Signed releases install from Home Assistant's update card into a spare slot. If the new one doesn't come up right, the device goes back to the old one by itself. 
Secure by default. SSH is off and keys only, web pages start closed, and a firewall lets in only what the device serves. 
Easy on the flash. About 35 MB written a day on a Show 8 2nd gen, so an old Echo's storage lasts. 
There's a lot more: a stream deck, a baby monitor, videos, casting from a phone, voice without Home Assistant. Setting it up covers all of it. 
Supported devices 

| Device | Model | Start here | Status |
|---|---|---|---|
| Echo Show 5, 2nd gen (2021, cronos ) | C76N8S | Quick start | In daily use; optional Linux 6.18 ( guide ) |
| Echo Show 5, 1st gen (2019, checkers ) | H23K37 | Quick start | In daily use |
| Echo Show 8, 1st gen (2019, crown ) | C7H6N3 | Quick start | In daily use |
| Echo Show 8, 2nd gen (2021, athena ) | A8H3N2 | install-athena.md | In daily use on two units |
| Echo Spot, 1st gen (2017, rook ) | VN94DQ | TECHO5 Spot | In daily use |
| Echo Dot, 2nd gen (2016, biscuit ) | RS03QR | TECHO5 Dot | In daily use |
| Echo, 2nd gen (2017, radar ) | XC56PY | TECHO5 Dot | Working on one unit |
| Echo Dot, 3rd gen (2018, donut ) | D9N29T | TECHO5 Dot | Working on two units |
| Echo Input (2018, cupcake ) | C1125P | TECHO5 Dot | Working on one unit |
| Echo Dot, 4th gen (2020, brownie ) | B7W64E | TECHO5 Dot | Working on one unit |
| Echo Dot, 4th gen with clock (2020, ganache ) | B7W644 | TECHO5 Dot | Working on three units |
| Echo, 4th gen (2020, laser ) | L4S3RE | TECHO5 Dot | Working on one unit |
| Echo Dot, 5th gen (2022, cannoli ) | C2N6L4 | TECHO5 Dot | In daily use on several units |
| Echo Pop, 1st gen (2023, churro ) | C2H4R9 | TECHO5 Dot | Working on one unit |
| Lenovo ThinkSmart View | CD-18781Y | install-thinksmart.md | Working on two units (ported by @tfitts ) |
| Skylight Calendar 15 , no unlock | 150-CAL | install-skylight.md | Working on one unit; screen and speaker, no microphone |
| Meta Portal , no unlock | Portal (2nd gen) | TECHO5 Panel | Tested on one |
| Android tablets , no unlock | Android 7.1 or later, ARM | TECHO5 Panel | Tested on a Fire HD 8, a Galaxy Tab S6 Lite and a wall panel | 
Buying a Show 8 second-hand? Go by the model number on the label (C7H6N3 is the 1st gen, A8H3N2 the 2nd). The listing or the box may not tell them apart. 
Hardware details for every device are in docs/devices.md . How TECHO5 compares with EchoLocal, EchoMuse, echo-dot-assist, Kiosk Satellite and View Assist: docs/comparison.md . 
Install 
Every Echo has to be unlocked first. The unlocks are other people's work, linked from each guide. 
New to this? Start with Getting started . It covers every device, in order, with what to check after each step. 
Echo Show 5 or 1st gen Show 8? Putting TECHO5 on an Echo Show is the short version: four steps, from the unlock to Home Assistant. 
Dots, the Spot and the rest: follow the "Start here" link in the device table . 
Once it's in Home Assistant, Setting it up covers photos, weather, cameras, music and the night settings. Every step by hand, and the fixes for what can go wrong, are in docs/install.md . 
What's new 
v1.6.86 (with spot-v1.4.86 and dot-v1.0.113): 
Two new devices: the Echo 4th gen ( guide ) and the Echo Dot 4th gen with clock ( guide ). 
The 1st gen Lenovo Smart Clock has an installer. It has been run on two clocks. ( guide ) 
Add-ons you allow can play sounds you upload. 
The Now Playing star shows and changes your Music Assistant favorites. 
With your own text-to-speech server, a reply starts playing sooner. 
Older changes are in docs/whats-new.md . Every release has the full list. 
Screenshots 
Straight from the device's own screen. All of them , including the Echo Show 8 and the Echo Spot. 

| Clock , weather and your own photos behind it | Alarm ringing , big enough to hit half awake |
|---|---|
| Now playing , with the album's cover | The glance strip : chips from Home Assistant |
| Weather for the week, with the rain radar a tap away | Privacy : every open door has a switch | 
Stock vs TECHO5 

| | Stock Echo (Alexa) | TECHO5 |
|---|---|---|
| System | Fire OS (Android) | Alpine Linux and one program |
| Assistant | Alexa, in Amazon's cloud | Home Assistant Assist, or your own speech servers and chat model |
| Where your voice goes | Amazon | Your Home Assistant, encrypted |
| Wake word | "Alexa" | Two at once: Alexa, Okay Nabu, Hey Jarvis and more, or your own |
| Screen | Alexa cards and ads | Clock, weather, dashboards, cameras, now playing, timers |
| Music | Amazon Music and skills | Music Assistant, AirPlay 2, Spotify Connect, DLNA, Bluetooth, radio |
| Alarms | Alexa | Ring on the device, even with Home Assistant down |
| Updates | Amazon's, whenever | From this repo, when you choose, with automatic fallback |
| Shopping and skills | Yes | No. Those are Alexa cloud services. | 
How well does it hear? 

| Device | Mics |
|---|---|
| Echo Show 5, 1st and 2nd gen | 2 |
| Echo Show 8, 1st and 2nd gen | 4 |
| Echo Spot | 4 |
| Echo Dot 2nd gen, Echo 2nd gen | 7 |
| Echo Dot 3rd and 4th gen, Echo Input | 4 |
| Echo Dot 5th gen | 3 |
| Lenovo ThinkSmart View | 2 | 
The wake word runs on the device. After that, what you say goes to your Home Assistant pipeline, so misheard words are mostly down to your speech-to-text, not the mics. Echo cancellation lets it hear you over its own music. 
On my Show 5 it hears me fine from across the room. With music playing I have to raise my voice. It won't match Alexa at its best, since it doesn't use Amazon's voice processing, but it gets better with every release. You can tune gain, mixing, noise reduction and more from Home Assistant: Microphone settings . 
Want a wake word that isn't in the list? Train one with wakesmith , our wake word trainer ( how ). 
Under the hood 

| Layer | What |
|---|---|
| Boot | The unlocked bootloader, a rebuilt kernel (the LineageOS 4.9 kernel, or TECHO5's own mainline kernel on the newer ports), and a rescue system that picks a slot |
| System | Alpine Linux in two read-only slots, with a trial-and-commit boot counter |
| Daemon | echod , one Go program: audio, wake word, screen, touch, camera, Bluetooth, updates |
| Home Assistant | The native ESPHome API: voice satellite, media player, camera, update, settings | 
docs/overview.md : how it all fits, on one page. 
docs/building.md : building it yourself. 
docs/porting-plan.md : how it was built, dead ends included. 
CONTRIBUTING.md : reporting problems and sending pull requests. 
Built on EchoLocal 
TECHO5 started from EchoLocal by Yuri Gelfand (MIT), which turns the Echo Dot 2 into an ESPHome Home Assistant satellite with one Go program. TECHO5's echod is that program, ported to the Show and grown from there. Much of it is still EchoLocal's code: the wake word engine, the audio client and the service framework. See NOTICE for the full attribution. 
Sister projects 
TECHO5 Dot : the Echo Dots, the Echo 2nd and 4th gen, the Echo Input and the Echo Pop. 
TECHO5 Spot : the Echo Spot, on its round screen. 
TECHO5 Panel : the Android app for the Meta Portal and tablets. 
TECHO5 ATHENA : the story of the 2nd gen Echo Show 8 port, which lives in this repository. 
All of them run the same daemon source, built per device. 
Community projects 
Things people have built on or around TECHO5 and shared in Show and tell . They're their authors' own projects, with their own licenses and support. 
techo5-openhab (patrik-dev, D1112 ): an Echo Show for openHAB instead of Home Assistant. 
techo5-controller (gsotti, D1108 ): one dashboard for a whole fleet of devices. 
mira-app (miraassist, D829 ): an LLM voice agent with a character per Echo. 
Techo5-Deck-Menu (aptonline, D697 ): a macOS menu bar app for TECHO5 Deck . 
WakeWordStudio_ha (Wadim-dev, D583 ): train wake words from Home Assistant. 
house-ava (chaoticdopey, D250 ): an Alexa replacement that runs without Home Assistant. 
Add-ons are listed in the catalog on each device's setup page. 
Made possible by 
TECHO5 exists because of these projects and the people behind them. The codename badges in the device table are photos from Wikimedia Commons; who took each one, and its license, is in docs/images/badges/CREDITS.md . 
The path here 
EchoLocal (MIT, Yuri Gelfand): the daemon TECHO5 is built on (see Built on EchoLocal ), and go-esphome-device , the ESPHome device API it speaks. 
amonet-cronos and kaeru (k4y0z, R0rt1z2 ): the bootloader unlock and recovery that make any of this possible. 
saiyaku-athena ( R0rt1z2 with bengris32 and FieryFlames (jackmthws); thanks to nuno407 for the META mode idea): the unlock for the 2nd gen Echo Show 8, on XDA . 
u-boot-amazon-echo ( @nuno407 ): the A/B layer for U-Boot behind the 2nd gen Show 8's opt-in boot layer, and its installer support ( #340 ). 
The mainline Linux kernel, and everyone who brought the MT8183 into it for its Chromebooks: the 2nd gen Show 8's kernel is built on their work. 
vpavlin/mt8183-camera (Václav Pavlín): cameras on MT8183 Chromebooks with no ISP firmware, on BayLibre's and MediaTek's sensor interface and CAMSV drivers. The 2nd gen Show 8's camera runs on those drivers; its OV13855 register tables are Rockchip's. 
@proffalken : the step-by-step install from Linux that Getting started and the cross-platform installers are based on. 
LineageOS 18.1 for cronos (unofficial, R0rt1z2), built on Amazon's GPL kernel source : the kernel TECHO5 rebuilds and the vendor drivers it keeps. TWRP stays as the way back. 
ShowAssist and the View Assist Companion App (Mark Parker): what ran the Show before TECHO5, and the first proof it could be a Home Assistant satellite. 
jxlarrea/lineageos-echo-show-camera : the OV02B10 camera driver and sensor fixes, the privacy latch, and echo cancellation work on the Echo Show family. 
bengris32/linux-mtk : the mainline MT8163 effort, a map of the hardware. 
The BQ Aquaris E10 GPL source release: MediaTek's ISP register map for this chip generation, which let the camera run from userspace. 
@Empty2k12 : the first hardware findings from an Echo Show 5 1st gen ( checkers ), including the recipe that made its speaker play, in pull request #2 . 
@JonGilmore : every 1st gen build tested on a real unit, two days of it. The microphones, the mute latch cutting their power, the camera and the spoken replies were all found or confirmed from what he reported. 
What runs on the device 
microWakeWord (Kevin Ahrendt), the ESPHome wake word models , and zserge/microwakeword for Go. 
Home Assistant and ESPHome : Assist, the native API, and the reason to build any of this. 
Music Assistant and Sendspin . 
Radio Browser , through Home Assistant's integration or directly, for stations near home. 
The rain map and weather alerts: the U.S. National Weather Service for the radar and the alerts (public domain), with the radar's map tiles from the Iowa Environmental Mesonet at Iowa State University; RainViewer for the radar outside the U.S.; NASA's GIBS for the Blue Marble map and NOAA's GOES satellites' clouds; GeoNames (CC BY 4.0) for the town names; and MeteoAlarm (EUMETNET, terms equivalent to CC BY 4.0) for the alerts in Europe and the outlines of its warning regions. 
Alpine Linux , BusyBox, Dropbear, wpa_supplicant, BlueZ , bluez-alsa (arkq), and webrtc-audio-processing . 
Go libraries: go-mp3 (Hajime Hoshi), godbus, gorilla/websocket, zeroconf, mewkiz/flac, pion/opus, cobra, viper, protobuf and the Go fonts; for calls, diago and sipgo (Emir Aganovic), Pion SRTP and RTP, and zaf/g711. 
See NOTICE for licenses of code carried in this repository. 
License 
MIT. See LICENSE and NOTICE . 
TECHO5 isn't affiliated with Amazon. Echo and Alexa are trademarks of Amazon.com , Inc.
