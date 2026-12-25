---
confidence: low
created: 2026-12-25
published: '2026-12-21T10:00:52Z'
signal: stars 1170
source: https://github.com/whstudio123/ChipCell
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# whstudio123/ChipCell

> Nguồn: https://github.com/whstudio123/ChipCell · 📅 2026-12-21T10:00:52Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
113 Commits 
113 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| docs | docs | docs | | |
| main | main | main | | |
| radio | radio | radio | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CMakeLists.txt | CMakeLists.txt | CMakeLists.txt | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| CONTRIBUTING.zh-CN.md | CONTRIBUTING.zh-CN.md | CONTRIBUTING.zh-CN.md | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE.md | NOTICE.md | NOTICE.md | | |
| NOTICE.zh-CN.md | NOTICE.zh-CN.md | NOTICE.zh-CN.md | | |
| README.md | README.md | README.md | | |
| README.zh-CN.md | README.zh-CN.md | README.zh-CN.md | | |
| ROADMAP.md | ROADMAP.md | ROADMAP.md | | |
| ROADMAP.zh-CN.md | ROADMAP.zh-CN.md | ROADMAP.zh-CN.md | | |
| partitions.csv | partitions.csv | partitions.csv | | |
| sdkconfig.defaults | sdkconfig.defaults | sdkconfig.defaults | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

ChipCell 

English · 简体中文 
How small can an LTE base station be if all you want is for one phone to load one web page? 
We fit it on a single ESP32-S31. The same chip transmits the LTE signal, authenticates the test SIM and serves the page. 
Warning 
RF transmission · Authorized, shielded labs only 
Flashing, power-up or reset can start transmission even without a test subscriber. A responding phone can keep the board transmitting indefinitely. Close the RF enclosure and isolate the reference feed before connecting USB. Power off before opening it. 
We tested in a controlled, RF-shielded environment. Follow local spectrum regulations, obtain any required authorization and prevent interference with other users. 

Quick start · Test SIM · Settings · Architecture · Results · Speed Up and Stability · RC filter · Roadmap 

Tested on iPhone 16 and vivo S17t · LTE Band 41 · 2500 MHz · 5 MHz TDD 
In separate shielded tests with Wi-Fi off, both phones registered with ChipCell over LTE and loaded http://172.16.0.1/ from the ESP32-S31. The default demo serves only this local page. The iPhone 16 pictured above shows the current 660-byte page with the logo in Safari. The vivo S17t loaded the original 166-byte text-only page in its built-in browser. 
vivo S17t photo · vivo screenshot · Results for both phones 
Key contributions 

A single-chip LTE base station. One ESP32-S31 handles radio timing, baseband processing, subscriber authentication and IP traffic for a commercial phone. The demo needs no external SDR or separate core network. Architecture · Phone tests 
Reverse engineering the ESP32-S31 TX RC filter. We identified the register pair and mode bit that govern transmit bandwidth, then measured 17 settings in each of two modes. Register map, analyzer traces and data 

How does LTE fit on a microcontroller? 

At 16 million complex samples per second, a 5 ms half-frame spans 80,000 IQ samples . How many actually change when the phone asks for a page? 
ChipCell fixes the cell layout and serves one subscriber, so it can prepare most of the waveform in advance. Downloads got faster when both ends spent less time waiting. The board uses more subframes to send data, and the phone gets an earlier chance to return TCP acknowledgments. Lookup tables and parallel processing leave more time to meet feedback deadlines. 
Replay the predictable parts. Sync signals, pilots and system information live in reusable waveform pages . The schedule repeats every 80 ms. The broadcast channel changes with the frame number, so the firmware selects one of 1,024 variants and overlays just four symbols. 
Use a narrow slice of spectrum more often. Of the cell’s 25 resource blocks, signaling uses three and downlink data uses eight. The S31 generates the reply with a 128-point inverse FFT at 1.92 Msps and interpolates to 16 Msps as it writes to radio memory. With the cache ready and the phone active, subframe 4 in even frames can also carry data, allowing one block every 10 ms. 
Encode the difference. Only 11 input bits can change in a random access response. The S31 combines one baseline and 11 precomputed masks with XOR. For larger downlink data blocks, the firmware expands the masks into a byte lookup table in PSRAM at startup. 
Keep the hardware and both cores busy. The S31 captures only the scheduled uplink window . As BitScrambler unpacks the next IQ group, CPU1 decimates the previous one. CPU0 then decodes the uplink while CPU1 stages the downlink waveform. CPU1 checks for the encoded data just before mixing. 
Prepare the next transmission early. Before reception, the S31 can stage an ACK and the next uplink grant in fast SRAM. Only 136 µs remain to switch buffers after subframe 9. After the last data segment, one extra grant lets the phone return a TCP acknowledgment sooner. The firmware also reserves a receive window for retries that cross the 80 ms cycle boundary. 
Speed Up and Stability → See the benchmarks, retry fixes and ten-minute phone test 
The trade-off is flexibility. Changing the resource layout requires new waveform tables, and downloads use only eight of the 25 blocks. See the radio diagram for the two interpolation methods, timed playback and uplink frequency tracking. 
First run 

Use an ESP32-S31-Function-CoreBoard-1 (N16R16) , a Band 41 phone and a programmable test USIM . Supply an isolated LTE reference at 2330.0 or 2624.6 MHz inside the shielded setup. 
Flash the firmware and provision the board once with the test USIM’s credentials. 
On each normal power-up the S31 searches for a reference cell. It uses a fresh calibration when available, otherwise the last verified correction for this carrier in NVS. It restarts once and broadcasts at 2500 MHz after timing checks. With saved calibration, removing the reference does not prevent transmission. Five minutes without a registered phone responding turns RF off. Registration, service restoration and valid scheduled uplink replies restart the timer. No serial commands are required. 
Select the test SIM for mobile data and turn off Wi-Fi. Open http://172.16.0.1/ when you see event=bearer_ready . Use automatic APN settings first. If the phone lacks a working profile, enter babylte (IPv4). 
Building from source? Activate the pinned ESP-IDF and run these commands in a clean project root. The defaults include phone access, authentication and the local page. No VM or Docker needed. 
idf.py --preview set-target esp32s31
idf.py --preview build 
Change the page, frequency, duration or Ethernet mode · eSIM and NoModem compatibility (unverified) 
Follow progress on the serial console 

USB Serial/JTAG, 115200 baud. Look for these keywords. During the broadcast each event appears on its first occurrence. 

| Serial keywords | What happened |
|---|---|
| phase=warmup → phase=scan | About ten seconds of warmup, then a reference search at the displayed khz |
| CAL_RESULT source=fresh → phase=apply | Calibration succeeded. At phase=restart the board reboots once to apply tx_hz |
| CAL_HOLDOVER source=cached → phase=apply | The search failed to produce a stable result. The board reuses the saved correction. Its age is unknown |
| EPS vectors=8 | Authentication data ready. With 0 , the cell can broadcast but the phone cannot register |
| phase=broadcast → event=on_air | TX initialization started, then the board completed the first broadcast half-frame |
| event=connection_request → event=authenticated → event=registered | Phone requested access, passed authentication and completed registration |
| event=bearer_ready | The board data interface is ready. Open http://172.16.0.1/ now |
| event=idle_timer_renewed → event=ue_reply | The timer first restarted at registration or service restoration, then the phone answered a scheduled uplink grant |
| event=ipv4_up | A complete IPv4 packet from the phone reached the gateway. It may be background traffic |
| event=http_syn → event=http_connected → event=http_get | The board received a connection request on port 80, completed the TCP handshake and received a complete GET for the home page. Confirm delivery on the phone |
| event=port_443 | The phone tried port 443 on the board. Check the URL scheme. Only HTTP is available |
| state=tx_complete rf=off | The idle timeout or fixed test duration elapsed and RF is off | 
state=no_reference means calibration failed and the board could not use a stored result. On a blank board, supply a live reference for the first calibration. See troubleshooting for other outcomes. 
Measured performance 

Separate shielded tests with each phone, ESP32-S31 at 320 MHz · Band 41 · 2500 MHz · 5 MHz · 25 RB · TDD configuration 1 . The cell uses PCI 42, PLMN 00101 and IPv4 APN babylte . All measurements except the iPhone 16 Safari test used the vivo S17t. 

| Test | Measurement | Result |
|---|---|---|
| vivo S17t · local HTTP download | 8 downlink PRBs, 4 KiB test body, two 60 s runs | 56.2 kbps (7,023 B/s) of HTTP body data across both runs. All 207 responses verified. |
| vivo S17t · default page | 55-byte GET, 660-byte body | 99.70% verified. Median 280 ms , P95 328 ms . |
| vivo S17t · longer requests | 505-byte GET, same page | 98.33% verified. Median 510 ms , P95 573 ms . |
| vivo S17t · 10 min of continuous requests | Short GETs followed by longer GETs | 99.30% verified overall. All 582 phone samples showed LTE data service. No board reset was observed. The longest gap between complete responses was 23.68 s . Delivery resumed without intervention. |
| iPhone 16 · Safari | First GET after broadcast started | Registered at 7.6 s . The board received the GET at 14.0 s , including time for user input. A private tab displayed the page and logo. | 
Each request for the default page opened a fresh TCP connection. Latency covers verified responses only. The 4 KiB download test used a separate firmware build. 
Speed Up and Stability · Earlier measurements and test methods · Roadmap 
One phone at a time. Voice, SMS, general paging and multi-user scheduling are unsupported. The experimental Ethernet build replaces the local page. 
Inside the ESP32-S31 TX RC filter 

We swept both TX filter registers together. At the same 60/60 setting, the measured −3 dB width of the transmit chain was 12.27 MHz in narrow mode and 35.69 MHz in wide mode . ChipCell uses narrow mode. 

SIGLENT SNA5082X · 2484 MHz multitone bench test · 80 MHz span · 100 kHz RBW. The test waveform leaves the center unexcited. The widths above come from the saved sweep data. The live LTE cell uses a 5 MHz channel at 2500 MHz. 
See the register map, bit 17 experiment, four analyzer screens and all 34 measurements → 
Inside the firmware 

Start at boot , follow radio playback and registration , then see the gateway and page . The architecture guide explains how both cores share the work. This repository contains the firmware and fixed waveform tables. Offline generators, host experiments and ESP-IDF are separate. 
Related projects include NoModem for LTE on the handset side, ESPsoup for radio scanning and ESP-SDR for raw IQ reception. ChipCell uses receive and PLL code from ESP-SDR. 
Contributing · Sources and credits · GPL-3.0-or-later 

About 
A single-chip LTE base station on ESP32-S31. One microcontroller authenticates a test SIM and serves a web page to a phone over 4G. Tested on iPhone 16 and vivo S17t in a shielded lab. 
Resources 
Readme 
GPL-3.0 license 
Contributing 
Contributing 
Activity 

Stars 
1.2k stars 
Watchers 
18 watching 
Forks 
229 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages