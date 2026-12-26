---
confidence: low
created: 2026-12-26
published: '2026-12-24T21:01:54Z'
signal: stars 157
source: https://github.com/Het-Bhavsar/loop0
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Het-Bhavsar/loop0

> Nguồn: https://github.com/Het-Bhavsar/loop0 · 📅 2026-12-24T21:01:54Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
5 Commits 
5 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ ISSUE_TEMPLATE | .github/ ISSUE_TEMPLATE | .github/ ISSUE_TEMPLATE | | |
| app | app | app | | |
| docs | docs | docs | | |
| firmware | firmware | firmware | | |
| hardware | hardware | hardware | | |
| mechanical | mechanical | mechanical | | |
| protocol | protocol | protocol | | |
| sdk | sdk | sdk | | |
| .gitignore | .gitignore | .gitignore | | |
| CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | CODE_OF_CONDUCT.md | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| SECURITY.md | SECURITY.md | SECURITY.md | | |
| THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | THIRD_PARTY_NOTICES.md | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Render 
LOOPØ 

An open wrist band with no screen, for people who want their raw data. Pulse light, ECG, motion and skin temperature. Boards, case, firmware and data format, all here. 
Why · Inside · Next to a WHOOP 5.0 · Schematics · Repository · Where it stands · Contribute · Licence 
For research, not a medical device. Read the open items before you build or wear one. 
Why 

Bands like this collect the most useful health signal there is: your body, all day and all night, for months. But the
raw signal stays with the company. You get scores. 
LOOPØ keeps the raw light, motion and ECG on the band, about 23 days of it by calculation, and hands it to you over Bluetooth in a
documented format. No account, no cloud, no membership. 
Inside 

| Pod | 37.6 × 24.8 × 10.1 mm, 43.3 × 25 mm with the metal frame |
|---|---|
| Processor and radio | Ambiq Apollo4 Blue Plus, Bluetooth LE. The metal frame is the antenna |
| Light | Three green, one red and one infrared LED, four photodiodes, Analog Devices ADPD4100 |
| ECG | Two steel electrodes on the skin, the metal frame for the other hand |
| Motion | TDK ICM-45686, 100 readings a second, also used to clean the pulse signal |
| Skin temperature | ams AS6221 |
| Memory | 8 MB NOR for the minute log, 512 MB NAND for raw signals |
| Guard | Renesas GreenPAK: if the firmware hangs, it switches the LEDs off and resets the processor |
| Charging | Wireless, from a pack with its own battery that slides onto the band |
| Battery | 20 × 20 × 4 mm Li-Po. Plan with about 130 mAh |
| Boards | Main 18.4 × 27.7 mm, 8 layers, 0.5 mm thick. Sensor board 4 layers, rigid-flex. Coil on a 2-layer flex. Charger 34 × 43 mm, 4 layers | 

Next to a WHOOP 5.0 

I used the WHOOP 5.0 as the yardstick: same kind of processor, same light layout, and the large parts in the same places on
a board of the same shape. The circuit, tracks, antenna, case lock and firmware are my own. 

The WHOOP side is a drawing I measured from the photos in its public FCC filing. The photos belong to WHOOP, so they are not
copied here. Open them and hold them against the renders: 

| Real WHOOP photos | Where |
|---|---|
| WHOOP 5.0 taken apart: main board front and back, sensor board, battery | FCC filing 2AJ2X-WG50, internal photos |
| Its slide-on charger taken apart | FCC filing 2AJ2X-WB50, internal photos |
| Teardown with the chips named | TechInsights, on Electronics360 | 

| | WHOOP 5.0 | LOOPØ |
|---|---|---|
| Size of the pod | 34.7 × 24 × 10.6 mm | 37.6 × 24.8 × 10.1 mm, larger with its frame |
| Light | 5 LEDs, 4 photodiodes | the same layout, ordinary 0603 LEDs |
| Light readings | 26 a second | 25 a second |
| ECG | only on the MG | yes, not proven yet |
| Battery life | 14 days | far less, and not measured |
| Water | 10 m for 2 hours | not proven |
| Raw signals for you | no | yes |
| Membership | needed | none | 
Every feature, part by part, with sources: docs/whoop-5.0.md . 
Schematics 

One block per function, signals from left to right, and a note where a value needs a reason. Fifteen sheets in all. 

| Board | Schematic | Board files | Fabrication |
|---|---|---|---|
| Main | PDF | PCB PDF, STEP | Gerbers, BOM, positions |
| Sensor | PDF | PCB PDF, STEP | Gerbers, BOM, positions |
| Charging coil | PDF | PCB PDF, STEP | Gerbers |
| Charger pack | PDF | PCB PDF, STEP | Gerbers, BOM, positions | 
Each board folder also has its EasyEDA Pro project ( .epro2 ) with the schematic and the layout together. Import it in EasyEDA Pro (File → Import). 
What's in this repository 

hardware/
main-board/ sensor-board/ charging-coil/ charger-board/
easyeda/ EasyEDA Pro project: schematic and PCB, editable
schematic/ PDF, Altium SchDoc
pcb/ PDF, STEP, renders, Altium PcbDoc
production/ Gerbers, BOM, positions, IPC-D-356 netlist
mechanical/
pod/ charger-pack/ assembly/ STEP and STL of every part
firmware/ band (Zephyr, Apollo4) and charger (CH32V003), with tests that run on a PC
protocol/ the Bluetooth protocol, one definition
sdk/ Python and JavaScript: connect, download, scores with open formulas
app/ the eight screens of the phone app. A design, no app yet
docs/ how it works, open items, comparison, build and test 
Where it stands 

| Schematics | Complete. Every connection compared with the board |
|---|---|
| Boards | Routed by hand. EasyEDA's rule check: 0 errors on all four |
| Case | Fits in the CAD model with the real part sizes. No drawings with tolerances yet |
| Antenna | Simulated: about 25 % of the power leaves the worn band. To be tuned on a real one |
| Firmware | Tests pass on a PC against models of the chips. Not built for the Apollo4 yet |
| Pulse, HRV, sleep code | Tested with made-up signals so far |
| First band | Not built | 
Bench tests 

| Part | Setup | Result |
|---|---|---|
| Pulse light, ADPD4100 | Analog Devices evaluation board, green LED, on my wrist | Clean pulse, within 2 bpm of my WHOOP | 
One person, one comparison, and the evaluation board's own optics, not the LOOPØ sensor board. 
What must happen before anyone orders boards: docs/open-items.md . 
Help wanted 

If you know rigid-flex, wearable ECG safety, small antennas, or have a chest strap and patience, open an issue. CONTRIBUTING.md says how. 
Licence 

Copyright 2026 Het Bhavsar. 

| Folder | Licence |
|---|---|
| hardware/ , mechanical/ | CERN Open Hardware Licence v2, Strongly Reciprocal |
| firmware/ , sdk/ , protocol/ , app/ | Apache License 2.0 |
| docs/ , this page and the pictures | Creative Commons Attribution-ShareAlike 4.0 | 
You may build, change and sell it. If you do, publish your changes to the hardware under the same licence and keep the notices. The name
LOOPØ is not part of the licence. Other people's work in here: THIRD_PARTY_NOTICES.md . 
LOOPØ is not made by, linked to or approved by WHOOP. WHOOP is a trademark of WHOOP, Inc. 
P.S. I have been a WHOOP user for a year and a half, and I love it. I just wish the ecosystem were more open. Data like
this is critical for building foundational health models, so open hardware with sensors of this grade can really help
all of us. 
— Het 

About 
An open wrist band with no screen: pulse light, ECG, motion and skin temperature, with your raw data. Boards, case, firmware and SDK. 
Topics 
easyeda ecg health-data heart-rate-variability open-source-hardware ppg wearable zephyr 
Resources 
Readme 
CERN-OHL-S-2.0 license 
Code of conduct 
Code of conduct 
Contributing 
Contributing 
Security policy 
Security policy 
Activity 

Stars 
157 stars 
Watchers 
2 watching 
Forks 
26 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages