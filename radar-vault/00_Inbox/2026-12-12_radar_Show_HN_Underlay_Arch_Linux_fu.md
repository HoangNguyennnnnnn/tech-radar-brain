---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://seg6.space/underlay/
published: "Fri, 11 Dec 2026 04:39:47 +0000"
---

# Show HN: Underlay, Arch Linux full screen on a Mac without dual booting

> Nguồn: https://seg6.space/underlay/ · 📅 Fri, 11 Dec 2026 04:39:47 +0000

Underlay is an app that runs Arch Linux on your Mac. Drag it to Applications and open it. The first time, it downloads Arch and installs it for you. After that, Linux starts in under a second. 
Open it Pick a username, a desktop and the Mac folders you want in Linux. 
Wait a few minutes It downloads Arch Linux ARM from Arch's servers and installs it. This happens once. 
Use Linux You land in your desktop. ⌃⌥⌘H takes you back to macOS, and Linux keeps running. 

brew install qemu -device virtio-gpu-gl-pci an ISO, a partitioner, a bootloader a guest-tools installer a config file What setting up a Linux VM on a Mac usually involves. Underlay does all of it for you. 

Linux takes over the whole Mac. It gets the full screen, every key and the trackpad, and it draws with the Mac's GPU. It feels like the laptop booted into Linux. 
Full screen Linux runs at the display's native resolution and covers all of it. 
Every key ⌘Tab, ⌘Space and the media keys go to Linux, so your own shortcuts work. 
The trackpad Linux reads your fingers directly, so scrolling, taps and gestures behave the way your desktop is set up. 
GPU acceleration Vulkan 1.4 and OpenGL 4.6 run on the Mac's GPU. Desktops, browsers and games all use it. 

How fast it is. All of these were measured on an M4 Pro MacBook Pro. 
How it is measured 
0.75 s Cold boot. From opening the app to the Linux login screen. 
120 fps Full refresh rate. Animations run at the display's 120 Hz with no skipped frames. 
<1 ms Added input lag. A trackpad touch reaches Linux in under a millisecond. 
2 % Idle CPU. An open Linux desktop doing nothing uses 2% of one core. 
78 × Faster shared folders. git status on a project in a Mac folder takes 1 ms from Linux. It used to take 78. 
32 Patches. Fixes and speed-ups to the Linux kernel, the GPU driver and the VM library. They are all written up . 

01 Smooth motion Linux draws in step with the Mac's display. 
Most VMs draw on their own clock, so frames show up late or get dropped. Underlay ties Linux to the Mac's display refresh, and each frame is shown once, when it's due. 
How frames are paced → 
02 Low overhead Only what changed gets redrawn. 
If the only thing moving is a blinking cursor, only those pixels are updated. A still screen costs the GPU close to nothing. 
How frames reach the screen → 
03 No hiccups Shaders are compiled before you need them. 
A GPU stalls the first time it sees a new effect. Underlay remembers every one it has seen and prepares them at startup, so apps you've used before don't stutter. 
The GPU driver changes → 

macOS is still right there. Linux has the screen, but your Mac folders, clipboard and apps are a shortcut or a command away. 
/mnt/mac Your Mac folders inside Linux, fast enough for builds and git. 
localhost A web server in Linux opens in a browser on the Mac. 
⌘C ⌘V Copy in one system and paste in the other. 
underlay make Run a Linux command from the Mac's Terminal. 
mac-open Open links, files and Mac apps from the Linux shell. 
sudo Touch ID works for sudo. 
Encryption The Linux disk can be encrypted and unlocked with Touch ID. 
Media keys Play, pause and skip control Spotify and Music on the Mac. 
pacman -Syu It's standard Arch. Install and update packages the usual way. 
⌃⌥⌘H Jump back to macOS. Linux keeps running. 

What's inside. Everything involved, from your desktop down to macOS. 
Your desktop yours Hyprland, Plasma, GNOME or whatever you set up. 
Arch Linux ARM unmodified packages The official packages, from Arch's own servers. 
underlayd Rust, libkrun, virtio The virtual machine: GPU, disk, network, sound and input. 
The app Swift, Metal Puts Linux on the display and sends it your keys and touches. 
macOS drivers, GPU, power Runs underneath and manages the hardware. 

Underlay is free and open source. It's GPL-3.0, and the code and docs are on GitHub. 

Download Underlay Source 
macOS blocks the first launch. To allow it, run this in Terminal: xattr -dr com.apple.quarantine /Applications/Underlay.app
