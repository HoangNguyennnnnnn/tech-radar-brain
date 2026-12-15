---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/millida/launcher
---

# millida/launcher

> Nguồn: https://github.com/millida/launcher

Minecraft launcher for Windows, macOS and Linux: Modrinth and CurseForge mods, Forge/Fabric/Quilt/NeoForge, automatic Java, skins, friends. Open source, Tauri 2 + React. 
https://millida.net/launcher 

| Instances | Catalog |
|---|---|
| Wardrobe | Your own server | 
English | Russian version: README.ru.md 
Install 
Windows : .exe installer Download and run the signed installer . The launcher opens by itself. 
If you see a blue window "Windows protected your PC": click "More info" , then "Run anyway" . 
The launcher updates itself. 
macOS : .dmg image or one command Drag Millida Launcher to "Applications". If macOS says the app is "damaged", run this in Terminal: 
chmod -R u+w "/Applications/Millida Launcher.app" && xattr -cr "/Applications/Millida Launcher.app" Or install with one command and skip that step: 
curl -fsSL https://launcher-storage.millida.net/setup/install.sh | sh Linux : Flatpak or one command flatpak install --user https://launcher-flatpak.millida.net/millida-launcher.flatpakref Without Flatpak (AppImage with a menu shortcut): 
curl -fsSL https://launcher-storage.millida.net/setup/install.sh | sh .deb and .rpm files are on the download page . 
FAQ 
Is it free? Yes. There are no ads and no extra software in the installer. 
Do I need a paid copy of Minecraft? No. You can play with just a nickname. If you own the game, you sign in through the official Microsoft window. The launcher never sees your password. 
Do I need to install Java? No. The launcher downloads the right version itself. 
My antivirus complains The VirusTotal report for every installer is at millida.net/launcher/antivirus . Download only from millida.net or from the releases page. Anything else is not ours. 
Something does not work Write in Discord or open an issue. Attach logs/launcher-latest.log from the instance folder to your report. 
Why does the launcher have telemetry? We want to learn about breakages before players write to support, and fix them faster. For example, on 13.10.2026 the crash events showed that some Fabric instances crash because of an old Fabric Loader. The same data shows which screens are slow and what people cannot find in the interface. When you sign in to a Millida account, the statistics are linked to it. Passwords, tokens, files and chat texts are never sent. You can turn it off in "Settings → Account → Usage statistics". The full list of what is sent and the code that sends it: TELEMETRY.md . 
How do I uninstall it? Windows: "Settings" → "Apps". macOS: move it to the Trash. Flatpak: flatpak uninstall net.millida.launcher . 
For developers 
Rust core (Tauri 2) and a React interface. License: GPL-3.0-only . Flag icons in the language picker: Twemoji , CC-BY 4.0. 
How to build it yourself · Architecture · How to send a fix · Vulnerabilities · Name and logo 
Why the code is open The launcher handles your Microsoft sign-in, the game files and network requests. The honest answer to "what does it do with my account" is to let you read all of the code. From January to June 2026, fake Minecraft clients infected more than a hundred thousand machines and stole exactly the Microsoft sign-in token. 
Official builds come only from millida.net/launcher and from the releases of this repository. 
We do not support third-party builds. You can still build the code for yourself. 
We accept fixes here, so every player gets them at once. 
GPL-3.0 gives you the right to fork. The brand, the keys and our services are not covered by it. See TRADEMARK.md . 
A fork needs its own name, its own icons and its own app registration in Azure ( MILLIDA_MS_CLIENT_ID ). Game installation, loaders, Java and Modrinth work without our servers. Millida sign-in, friends, skins, the rating, the hosting panel and the CurseForge proxy use api.millida.net . 
Copyright / DMCA 
Copyright and DMCA takedown notices: dmca@millida.net . What a notice must contain: DMCA.md . 
NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT. Minecraft is a trademark of Mojang Synergies AB / Microsoft; all rights to the game belong to their owners.
