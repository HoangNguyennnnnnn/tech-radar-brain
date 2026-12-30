---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/TheOfficialFloW/Q-HEN
published: "2026-12-29T12:40:11Z"
signal: stars 206
---

# TheOfficialFloW/Q-HEN

> Nguồn: https://github.com/TheOfficialFloW/Q-HEN · 📅 2026-12-29T12:40:11Z

⭐ 206 (repo tạo 2026-12-29) · Rust — Android 15 for PlayStation Portal

Branches Tags 

Open more actions menu 

Latest commit 

History 
9 Commits 
9 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| android | android | android | | |
| crates | crates | crates | | |
| host | host | host | | |
| mk | mk | mk | | |
| .dockerignore | .dockerignore | .dockerignore | | |
| .gitignore | .gitignore | .gitignore | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| Cargo.toml | Cargo.toml | Cargo.toml | | |
| Dockerfile | Dockerfile | Dockerfile | | |
| LICENSE | LICENSE | LICENSE | | |
| Makefile | Makefile | Makefile | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| rustfmt.toml | rustfmt.toml | rustfmt.toml | | |
| screenshot.png | screenshot.png | screenshot.png | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Q-HEN: Android 15 for PlayStation Portal 

Q-HEN lets you unlock your PlayStation Portal and install an Android 15 Generic System Image (GSI) . 

Important 
Disclaimer: This is an independent personal project, not affiliated with or endorsed by any company or employer. 
Use at your own risk: This software is provided as-is without warranty, and the authors are not responsible for any damage, data loss, or bricked devices. 
Supported models: Original PlayStation Portal ( CFI-Y1000 / CFI-Y1001 / CFI-Y1016 ). Newer 128 GB models ( CFI-Y2100 / CFI-Y2105 / CFIJ-18100 ) are not supported. 
Requires firmware 7.3.0 (October 8, 2026) or earlier: The eMudhra MITM vulnerability used for untrusted JavaScript code execution was patched in 7.3.2 , and the ABL bootloader unlock vulnerability ( 07665c08352d ) was patched in 8.0.0 . Factory-sealed devices typically ship on 5.1.0 (or 1.0.0 on earlier models). 

Specifications 

| Component | Details |
|---|---|
| SoC | Qualcomm Snapdragon SG4150P |
| CPU | 8-core aarch64 (4× 300 MHz – 1.90 GHz + 4× 300 MHz – 2.40 GHz) |
| GPU | Qualcomm Adreno 610 (320 MHz – 1.11 GHz) |
| RAM | 4 GB |
| Storage | 16 GB eMMC (~6.3 GB usable) |
| Display | 1920 × 1080, 60 Hz, 500 nits |
| OS / Kernel | Android 15 (Linux 5.15.74) | 
Features 

Android 15 GSI: Full Android app support with ~6 GB of usable storage. 
Bluetooth: Wireless audio, controllers, keyboards, and mice. 
DualSense: Full gamepad input, dual virtual touchpads, rumble, RGB lightbar tile, and mic-mute LED sync. 
PlayStation Link: Native PULSE Explore / Elite support. 
Recovery menu: Accessible at boot by holding Volume Up . 
Prerequisites 

A Linux x86_64 host is required to build and install Q-HEN. 
System Packages (Debian / Ubuntu) 

sudo apt update
sudo apt install -y \
build-essential git curl unzip xz-utils python3 \
clang llvm lld make e2fsprogs util-linux default-jdk adb \
network-manager dnsmasq-base iptables iw 
Install mitmproxy ( 12.3+ with --emudhra , required by qhen_serve ): 
curl -fsSL https://downloads.mitmproxy.org/12.3.1/mitmproxy-12.3.1-linux-x86_64.tar.gz \
| sudo tar -xz -C /usr/bin 
Android SDK & NDK 

Install Build-Tools 34.0.0 , Platform android-34 , and NDK 26.3.11579264 , and export ANDROID_HOME (if you use a different installed NDK revision, set ANDROID_NDK_HOME explicitly): 
export ANDROID_HOME="$HOME/Android/Sdk"
export PATH="$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/tools/bin:$ANDROID_HOME/platform-tools"
echo 'export ANDROID_HOME="$HOME/Android/Sdk"' >> ~/.bashrc
echo 'export PATH="$PATH:$ANDROID_HOME/tools:$ANDROID_HOME/tools/bin:$ANDROID_HOME/platform-tools"' >> ~/.bashrc

curl -fsSL https://dl.google.com/android/cli/latest/linux_x86_64/install.sh | bash
~/.local/bin/android sdk install "build-tools;34.0.0" "platforms;android-34" "ndk;26.3.11579264" 
Rust Toolchain ( rustup ) 

curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
. "$HOME/.cargo/env"
rustup default stable
rustup target add aarch64-linux-android aarch64-unknown-linux-musl 
Build 

Fetch Cargo dependencies once and build all host and Android artifacts: 
cargo fetch --locked
make -j"$(nproc)" 
If ANDROID_HOME is in a non-default location: 
ANDROID_HOME=/path/to/android-sdk make -j"$(nproc)" 
Docker Alternative 

Build everything in Docker and export all artifacts to the repo directory: 
docker build --target export -o . . 
You still need the host runtime tools ( e2fsprogs , util-linux , adb , and for qhen_serve : network-manager , dnsmasq-base , iptables , iw , mitmproxy 12.3+ ) to run the exported binaries on your host. 
Installation 

Important 
Never connect the PlayStation Portal to an unproxied Wi-Fi access point, or else you may accidentally download and install an unsupported firmware. Keep the Portal connected through qhen_serve until Android 15 GSI is installed. 

Prepare Exploit 

Clone the exploit repository: 
git clone https://github.com/milh0usec/psportal-6.0.0-root 
Stage build/www_fw73/ from 7_3_0_WIP/ and inject your local ~/.android/adbkey.pub : 
adb start-server
python3 - <<'EOF'
import pathlib, sys
sys.path.insert(0, "psportal-6.0.0-root/tools")
import build_and_flash as bf
d = bf.stage_fw73_variant(with_apk=False)
key = (pathlib.Path.home() / ".android/adbkey.pub").read_text().strip()
p = d / "root_adb_payload.js"
p.write_text(p.read_text().replace("__ADB_PUB_KEY__", key, 1))
r = d / "root_adb.js"
cmd = 'F=/dev/__properties__/u:object_r:build_prop:s0; O=$(grep -abom1 ro.debuggable $F); [ $O ] && printf 1 | dd of=$F bs=1 seek=$((${O%%:*}-92)) conv=notrunc'
r.write_text(r.read_text().replace('"#!/system/bin/sh",', f'"#!/system/bin/sh", "{cmd}",', 1))
EOF 
Connect the PlayStation Portal 

qhen_serve allows .pup updates up to 6.0.0 , blocks anything newer, and serves the staged web assets. Choose one of the two connection modes below and keep qhen_serve running through both Update to 6.0.0 and Root and Unlock Bootloader : 
Variant 1: Wi-Fi AP Mode (Recommended) 

Use this if your host has a dedicated AP-capable Wi-Fi adapter (e.g., a USB Wi-Fi dongle) while keeping another interface (such as Ethernet) with a working internet connection: 
Start qhen_serve to create the Q-HEN access point ( 10.42.0.1/24 ): 
sudo ./build/host/qhen_serve --web-dir psportal-6.0.0-root/build/www_fw73 

On the PlayStation Portal, open Settings → Network → Set Up Internet Connection and connect to the Q-HEN access point. 

Variant 2: HTTP Proxy Mode ( --proxy ) 

Use this if your host does not have an AP-capable Wi-Fi adapter and your host and Portal are on the same LAN: 
Start qhen_serve in standalone proxy mode (listens on port 8080 by default; no sudo required): 
./build/host/qhen_serve --proxy --web-dir psportal-6.0.0-root/build/www_fw73 
Note the <HOST_IP>:8080 address printed in the terminal ( [+] Configure HTTP proxy on Portal: <HOST_IP>:8080 ). 

On the PlayStation Portal, open Settings → Network → Set Up Internet Connection , select your Wi-Fi network, and choose Set Up Manually : 
Leave IP Address Settings on Automatic and DNS Settings on Automatic . 
Set Proxy Server to Use and enter <HOST_IP> in Address . 
Save and connect to the network. 

Update to 6.0.0 

Note 
Skip this step if your PlayStation Portal is already on firmware 6.0.0 through 7.3.0 . Under no circumstances should you perform a manual firmware update. 

If your PlayStation Portal is on an older firmware (such as factory 5.1.0 or 1.0.0 ), update it safely to 6.0.0 while connected through qhen_serve : 
On the PlayStation Portal, trigger System Software Update (or proceed through initial setup). 
Wait until you see [*] Fetching info.json: https://dwc.dl.playstation.net/dwc/prod/... in the qhen_serve logs, confirming qhen_serve intercepted the update check and served 6.0.0 . 
If you do not see that log line, never click Download . 
Let the update install and reboot. 
Once on 6.0.0 , stay connected through qhen_serve and proceed to the next step. 
Note 
If you see [!] Blocked PUP targeting firmware 8.0.0 (max 6.0.0): ... in the qhen_serve logs, your PlayStation Portal is already on firmware 6.0.0 or newer and no update is needed — proceed directly to Root . 

Root 

Open the Portal's embedded browser: 
Initial setup: proceed to System Software Update , then press View Details . 
Already set up: open Settings → Legal Notices → Other Documents and click any link (or open the PSN sign-in page). 

Tap Jailbreak and wait for [REPORT] raw.verdict: SHELL_OK in the qhen_serve logs (if the exploit fails, reboot the Portal and try again). 

Connect over root ADB ( <PORTAL_IP> is 10.42.0.x in AP mode or your Portal's LAN IP in --proxy mode): 
adb connect <PORTAL_IP>:5555
adb root
adb connect <PORTAL_IP>:5555 

Decrypt 8.0.0 Firmware 

Download PS_Portal_remote_player_8.0.0.pup on the host, serve it to the Portal over adb reverse (since qhen_serve blocks 8.0.0 .pup downloads), decrypt it on the device, and pull the .zip back to your host: 
curl -fLO http://dwc.dl.playstation.net/dwc/prod/M1zrjgm2VFNiAdesQ9RJWXY5ILZkhE0o/package/2026_1116/3443b923502bd29b5ab564c8e9b5e6772120933fd413b3c9bf1e599e8fce03bd/PS_Portal_remote_player_8.0.0.pup

adb push build/android/qhen_pup_decrypt /data/local/tmp/
adb shell chmod 755 /data/local/tmp/qhen_pup_decrypt

adb reverse tcp:8000 tcp:8000
python3 -m http.server 8000 --bind 127.0.0.1 &
HTTP_PID=$!

adb shell '/data/local/tmp/qhen_pup_decrypt -i http://127.0.0.1:8000/PS_Portal_remote_player_8.0.0.pup -o /data/ota_package/PS_Portal_remote_player_8.0.0.zip'

kill "$HTTP_PID"
adb reverse --remove tcp:8000

adb pull /data/ota_package/PS_Portal_remote_player_8.0.0.zip .
adb shell rm -f /data/ota_package/PS_Portal_remote_player_8.0.0.zip 
Unlock Bootloader 

Run qhen_unlock to unlock the bootloader and install qhen_init and patched recovery. The device will reboot three times automatically — do not power off the device : 
adb push build/android/qhen_unlock /data/local/tmp/
adb shell chmod 755 /data/local/tmp/qhen_unlock
adb shell /data/local/tmp/qhen_unlock --install 
Unlocking wipes all device data and settings. Once unlocked, your device will always display Your device has loaded a different operating system at boot. That is intended. 
Build Q-HEN Android 15 GSI 

Build the Q-HEN Android 15 GSI OTA on the host: 
./build/host/qhen_ota_build --gsi \
-i PS_Portal_remote_player_8.0.0.zip \
-o PS_Portal_remote_player_8.0.0_gsi.zip 
If you are updating an existing Q-HEN GSI installation and want to keep your user data, pass --no-wipe (do not pass --no-wipe when switching from stock firmware to GSI). 
Install Q-HEN Android 15 GSI 

Reboot the PlayStation Portal (with USB unplugged) while holding Volume Up to enter Android recovery. Once in recovery, connect it to your host over USB, use Volume Up / Volume Down to navigate and the Power button to select Apply update from ADB , then sideload the GSI OTA: 
adb sideload PS_Portal_remote_player_8.0.0_gsi.zip 
Enjoy Android on your PlayStation Portal! 
Updating Q-HEN GSI via fastbootd 

Important 
This method is only supported when updating an existing Q-HEN GSI installation on the same base firmware version (do not use it when switching from stock firmware to GSI). 

Build only system.img and vbmeta_system.img with --images : 
./build/host/qhen_ota_build --gsi --images \
-i PS_Portal_remote_player_8.0.0.zip \
-o gsi_images 
Connect the PlayStation Portal over USB, reboot into userspace fastbootd , and flash the images: 
adb reboot fastboot
fastboot flash system gsi_images/system.img
fastboot flash vbmeta_system gsi_images/vbmeta_system.img
fastboot reboot 
Returning to Stock Firmware 

To return to stock 8.0.0 PlayStation Portal OS while retaining your bootloader unlock and Q-HEN recovery, build a signed stock OTA with --stock : 
./build/host/qhen_ota_build --stock \
-i PS_Portal_remote_player_8.0.0.zip \
-o PS_Portal_remote_player_8.0.0_stock.zip 
Then reboot into Q-HEN recovery (hold Volume Up with USB unplugged), connect USB, select Apply update from ADB , and sideload it: 
adb sideload PS_Portal_remote_player_8.0.0_stock.zip 
Caution 
Passing --unpatched together with --stock builds an unpatched stock OTA. Installing it will permanently remove the unlock and Q-HEN recovery , and you will not be able to return to Q-HEN . 

Mesa Turnip Driver 

Prebuilt Mesa Turnip Vulkan driver packages for the PlayStation Portal's Adreno 610 GPU — which can improve compatibility and boost performance in emulators that support custom Vulkan drivers — are available at TheOfficialFloW/mesa ( latest release ). 
Important Warnings 

There is no public EDL firehose for the PlayStation Portal and no bootloader fastboot ( ABL does not support fastboot flash or fastboot boot ). Q-HEN's Android recovery (including userspace fastbootd and root adb ) only works because our patched init_boot + vbmeta chain intercepts Volume Up at boot and loads the patched recovery ramdisk in memory. 
Because there is no EDL firehose or bootloader fastboot to recover from a brick, never flash or erase bootloader, firmware, AVB, kernel, or vendor partitions ( vbmeta , init_boot , recovery , boot , vendor_boot , dtbo , vendor , abl , xbl , tz , super , misc , etc.) over fastbootd or adb . Overwriting or breaking AVB verification on vbmeta , init_boot , recovery , boot , vendor_boot , dtbo , or vendor will permanently lock you out of recovery and brick the device. 
Also never manually switch A/B slots (e.g. via fastboot set_active or bootctl ): if Q-HEN's patched init_boot / recovery is not installed on the other slot, switching to it can lock you out of recovery. 
Only the following partitions are safe to flash or erase (when Q-HEN is already installed on the same base firmware version): 
system ( system_a , system_b ) 
vbmeta_system ( vbmeta_system_a , vbmeta_system_b ) 
userdata 
cache 
Credits 

Thanks to sy1ens and redmoneydash for qLiteOut. 
Discord 

Join our Discord channel . 

About 
Android 15 for PlayStation Portal 
Resources 
Readme 
MIT license 
Activity 

Stars 
206 stars 
Watchers 
5 watching 
Forks 
19 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
