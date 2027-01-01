---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/exoharness/firecracker-macos
published: "2026-12-31T19:46:44Z"
signal: stars 163
---

# exoharness/firecracker-macos

> Nguồn: https://github.com/exoharness/firecracker-macos · 📅 2026-12-31T19:46:44Z

⭐ 163 (repo tạo 2026-12-31) · Rust — Firecracker as a native macOS process on Apple Silicon, for development

Branches Tags 

Open more actions menu 

Latest commit 

History 
15 Commits 
15 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| crates | crates | crates | | |
| patches | patches | patches | | |
| test | test | test | | |
| .gitignore | .gitignore | .gitignore | | |
| Cargo.lock | Cargo.lock | Cargo.lock | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| build.sh | build.sh | build.sh | | |
| entitlements.plist | entitlements.plist | entitlements.plist | | |
| upstream.env | upstream.env | upstream.env | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Firecracker for macOS 

Adapts Firecracker 1.19.0 to run directly
on a Mac with Apple Silicon. Each VM is one firecracker process that uses Apple's
Hypervisor.framework, so you don't need a Linux VM around it. 
Use it to develop on a Mac what you run on Firecracker in production. The API, the guest's devices,
and the snapshot code are Firecracker's own, so your code talks to the same VMM in both places. 
We built it for Exo , and it supports the parts of Firecracker
that Exo uses. Run it for local development only: it has no jailer or seccomp filters. The Firecracker
team doesn't maintain this project. 
How it works 

Firecracker normally asks KVM, the hypervisor in the Linux kernel, to run a VM. This project swaps the
crate that talks to KVM with an alternative that makes the same requests to Hypervisor.framework, the
hypervisor built into macOS. The rest of Firecracker's code still handles the API, the virtual disks,
and the snapshots, with a small patch where it depends on Linux. 
macOS has no TAP devices or nftables, so the firecracker process also contains a small network stack.
It applies the firewall rules and passes the guest's traffic to ordinary macOS sockets. See Change the code for the list of replaced crates. 
Install 

You need a Mac with Apple Silicon and macOS 15 or newer. 
version=1.19.0-3
name=firecracker-macos-v $version -aarch64
url=https://github.com/exoharness/firecracker-macos/releases/download/v $version curl -fLO " $url / $name .tgz " curl -fLO " $url / $name .tgz.sha256 " shasum -a 256 -c " $name .tgz.sha256 " tar -xzf " $name .tgz " --strip-components 1 " $name /firecracker " ./firecracker --version 
Download it with curl as shown. macOS blocks the binary if you download it in a browser, because it
isn't signed with an Apple developer account. 
Start a VM 

A VM needs a Linux kernel and a disk. The Firecracker project publishes both for its own tests, about
120 MB together: 
files=https://s3.amazonaws.com/spec.ccfc.min/firecracker-ci/20261105-6ea6634994fa-0/aarch64
curl -f " $files /vmlinux-6.18.56 " -o vmlinux
curl -f " $files /ubuntu-24.04.squashfs " -o ubuntu.squashfs 
Describe the VM in vm.json : 
cat > vm.json << ' JSON ' { "boot-source": { "kernel_image_path": "vmlinux", "boot_args": "console=ttyS0 reboot=k panic=1 quiet init=/bin/bash" }, "drives": [ { "drive_id": "rootfs", "path_on_host": "ubuntu.squashfs", "is_root_device": true, "is_read_only": true } ], "machine-config": { "vcpu_count": 2, "mem_size_mib": 512 } } JSON 
Start it: 
./firecracker --no-api --config-file vm.json 
You get a root shell in Ubuntu. Its disk is read-only, and it has no network. Type exit to stop the
VM. 
To control a VM from your own code, start ./firecracker --api-sock firecracker.sock and send it the
same requests as on Linux. Firecracker's getting started guide and API specification apply, except for the differences listed here and the network setup. 
What differs from Linux 

| Part | On macOS |
|---|---|
| Isolation of the process | No jailer or seccomp filters. Exo limits the process with Seatbelt, the macOS sandbox. |
| Network | A network inside the firecracker process replaces TAP devices and nftables. It carries TCP and UDP over IPv4, and only the gateway answers pings. |
| Snapshots | A snapshot from a Mac doesn't load on Linux, or the other way around. |
| Disk syncs | Like Linux, it calls fsync , but on macOS that doesn't empty the drive's own cache. The last writes can be lost if the Mac loses power. |
| Not supported | vhost-user, io_uring, PCI devices from the host, huge pages, and page faults handled by another process. | 
Give a VM a network 

Firecracker reads the network's settings from a JSON file in its working directory. The file has the
name you set as host_dev_name , such as tap0 , and these fields: gateway , guest , host , interface , and rules . test/fc.py has a complete example. 
rules holds the nftables commands that Exo writes on Linux. Without rules, the network blocks all
traffic. Firecracker rejects a command it doesn't support. 
While the VM runs, Firecracker listens on a Unix socket next to that file, such as tap0.sock . Each
connection takes one request: 

| Send | What happens |
|---|---|
| nft , a line break, and commands until the end of the input | Applies all the commands, or none if one fails. Answers ok or the error. |
| connect and a line break | Connects to that port in the guest. After the answer ok , the socket carries the connection. | 
Build it yourself 

You need Apple's command line tools ( xcode-select --install ) and rustup , which
installs the Rust version that Firecracker uses. 
./build.sh 
This downloads Firecracker's source, applies the changes in this repository, and writes build/bin/firecracker . It also signs the binary with permission to use the hypervisor, which works
without an Apple developer account. 
Change the code 

build.sh applies patches/firecracker.patch to Firecracker's source. The patch is small because most
of the work happens in crates/ . Firecracker reaches Linux through a few Rust crates, and Cargo
swaps them for these, which have the same API: 

| Crate | What it does on macOS |
|---|---|
| kvm-ioctls | Runs the VM with Hypervisor.framework instead of KVM |
| vmm-sys-util | Adds eventfd, epoll, and timerfd to the original crate, using pipes and kqueue |
| network | Replaces TAP devices and nftables |
| linux-libc , memfd , and userfaultfd | Define Linux names and calls that macOS doesn't have | 
Edit the crates in place. To change the patch, edit the source in build/firecracker , then save it: 
git -C build/firecracker add --intent-to-add . # includes new files in the patch git -C build/firecracker diff --no-ext-diff -- . ' :!Cargo.lock ' > patches/firecracker.patch
cp build/firecracker/Cargo.lock . 
Test 

The tests start VMs, so run them on your Mac. GitHub's Macs can't start VMs, and CI only checks the
build and the network rules. 
You need Docker, brew install e2fsprogs , and Exo's guest files. Put vmlinux and exo-firecracker-initramfs.cpio in build/guest , then run: 
test/rootfs.sh # makes the disk for the test VMs test/run.sh # runs every test test/run.sh snapshot # runs the tests whose name contains "snapshot" 
Release 

Set RELEASE in upstream.env , merge it, and push the tag v<RELEASE> . GitHub builds the archive and
publishes it with its SHA-256. 
Contributors 

About 
Firecracker as a native macOS process on Apple Silicon, for development 
Resources 
Readme 
Apache-2.0 license 
Activity 
Custom properties 

Stars 
163 stars 
Watchers 
1 watching 
Forks 
10 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
