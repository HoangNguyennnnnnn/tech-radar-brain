---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/DerpcatMusic/KONTRA
---

# DerpcatMusic/KONTRA

> Nguồn: https://github.com/DerpcatMusic/KONTRA

Free, open-source sampler that plays Kontakt and UVI / Falcon libraries. CLAP, VST3, AU and standalone for Windows, macOS and Linux. 
https://derpcatmusic.github.io/KONTRA/ 
KONTRA 

One free, open-source sampler for the libraries you paid for. 
KONTRA is a plugin that plays Kontakt and UVI / Falcon sample libraries, aiming to sound and behave like the originals and then to do more. 
Website · Progress and roadmap · Releases 
Downloads 

A new release most days · CLAP, VST3 and Standalone · All releases and what changed in each 

Alpha software. It loads and plays many Kontakt and UVI libraries, some of them closely, none of them perfectly yet. Expect wrong sounds, dead controls and changes between releases; it is not yet a replacement for Kontakt or Falcon. 
Where it stands 
Progress shows it with numbers: for each test library, how many of the same notes, chords and phrases sound the same in KONTRA as in Kontakt, and what differs in the ones that do not. The same page lists the open problems and the latest releases. 

| | Today |
|---|---|
| Kontakt libraries | Load and play; sound is measured against Kontakt per library on the Progress page |
| Instrument panels and scripts | Each library's own interface is drawn and scripted; not every control works yet |
| Effects | Many Kontakt effects are modelled; some are still passed through unprocessed |
| UVI / Falcon libraries | Sample playback, scripts and interfaces work in part; sound is not yet measured |
| Plugin & app | CLAP and VST3 everywhere, Audio Unit on macOS, standalone app on Windows and Linux | 
Feature by feature: progress . 
Running standalone 
The release archives include a standalone executable alongside the CLAP and VST3 bundles ( ./KONTRA --help on Linux, .\KONTRA.exe --help on Windows) to list audio/MIDI device and buffer flags. 
From source: 
cargo run -p kontra-plugin --features standalone --bin kontra-standalone Something is wrong? 
Open an issue with the library, what you did and what you heard or saw. Questions and ideas go in Discussions . 
How it is built 
One engine plays everything: each format front end translates a library's zones, modulation, effects, scripts, and interface into a shared instrument model, and a single audio engine and UI layer render it. 
Every change arrives as a pull request whose title says what changed in plain words; a release is cut most days, numbered 0.MINOR.PATCH , with notes that credit each change to its pull request and author. Details in CONTRIBUTING.md . 
Contribute 
Apache-2.0 . Bring your own legally usable libraries; purchase alone may not authorize third-party playback. Parser redistribution rights remain unresolved. Legal details . 
Kontakt and Native Instruments are trademarks of Native Instruments GmbH; UVI and Falcon are trademarks of UVI / Univers Sons; all other product names, library names, and trademarks belong to their respective owners. KONTRA is an independent open-source project and is not affiliated with, sponsored by, or endorsed by any of them.
