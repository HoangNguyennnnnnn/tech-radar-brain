---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/mahimairaja/tinyasr.blood
published: "2026-12-30T13:20:49Z"
signal: stars 251
---

# mahimairaja/tinyasr.blood

> Nguồn: https://github.com/mahimairaja/tinyasr.blood · 📅 2026-12-30T13:20:49Z

⭐ 251 (repo tạo 2026-12-30) · Python · chủ đề: apple-silicon, asr, blood, gpu, macos, metal — TinyASR's model in Blood and Metal - 190x Faster than realtime ( GPU Version )

Branches Tags 

Open more actions menu 

Latest commit 

History 
33 Commits 
33 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github | .github | .github | | |
| assets | assets | assets | | |
| dist | dist | dist | | |
| kernels | kernels | kernels | | |
| python | python | python | | |
| reference | reference | reference | | |
| scripts | scripts | scripts | | |
| .gitignore | .gitignore | .gitignore | | |
| LICENSE | LICENSE | LICENSE | | |
| NOTICE | NOTICE | NOTICE | | |
| README.md | README.md | README.md | | |
| dev.blood | dev.blood | dev.blood | | |
| encoder.blood | encoder.blood | encoder.blood | | |
| fbank.blood | fbank.blood | fbank.blood | | |
| gdec.blood | gdec.blood | gdec.blood | | |
| gmain.blood | gmain.blood | gmain.blood | | |
| gpu_encoder.blood | gpu_encoder.blood | gpu_encoder.blood | | |
| head.blood | head.blood | head.blood | | |
| kernels.metal | kernels.metal | kernels.metal | | |
| kernels_embed.blood | kernels_embed.blood | kernels_embed.blood | | |
| live.blood | live.blood | live.blood | | |
| metal_bridge.h | metal_bridge.h | metal_bridge.h | | |
| metal_bridge.m | metal_bridge.m | metal_bridge.m | | |
| metal_stub.c | metal_stub.c | metal_stub.c | | |
| package.blood | package.blood | package.blood | | |
| pieces.blood | pieces.blood | pieces.blood | | |
| rnnt.blood | rnnt.blood | rnnt.blood | | |
| text.blood | text.blood | text.blood | | |
| tzf.blood | tzf.blood | tzf.blood | | |
| util.blood | util.blood | util.blood | | |
| vad.blood | vad.blood | vad.blood | | |
| wav.blood | wav.blood | wav.blood | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Speech to text on your Mac's GPU. 10 minutes of audio in about 3 seconds. 

Give it a recording, or just talk to it. It runs TinyASR 's speech model on the Mac GPU, so there is no API key and no per-minute bill. 

| 10 minutes of speech, M4 MacBook, model loading included | tinyasr.blood | TinyASR, 4 threads |
|---|---|---|
| Cut at silences (use this one) | about 3 s | 3.9 s |
| Cut every 20 seconds, a few words can go missing | about 1.5 s | 2.3 s | 
Try it 

You need an Apple Silicon Mac on macOS 15 or later. 
hf download mahimairaja/tinyasr.blood tinyasr-blood en-es-it-pt.tzf.gz silero_vad.onnx --local-dir tinyasr.blood && cd tinyasr.blood
chmod +x tinyasr-blood && xattr -c tinyasr-blood && gunzip -k en-es-it-pt.tzf.gz 
A recording (the first line converts it to the 16 kHz mono WAV the tool needs): 
ffmpeg -i your-audio.m4a -ar 16000 -ac 1 -c:a pcm_s16le your-audio.wav
./tinyasr-blood transcribe en-es-it-pt.tzf your-audio.wav --vad silero_vad.onnx 
Your microphone. Finished sentences print as you talk, and Ctrl-C stops it: 
./tinyasr-blood live en-es-it-pt.tzf --vad silero_vad.onnx --mic 
xattr -c is there because the tool is not notarized by Apple yet. 
Options 

| Command | What it does |
|---|---|
| transcribe MODEL FILE.wav --vad silero_vad.onnx | Cuts at silences |
| transcribe MODEL FILE.wav | Cuts every 20 seconds: faster, but words at a cut can go missing |
| live MODEL --vad silero_vad.onnx --mic | Listens to the built-in microphone |
| live MODEL --vad silero_vad.onnx FILE.wav | Runs a recording through live mode | 
Without --mic or a file, live reads raw 16 kHz audio from stdin. Add --time to transcribe to see where the time goes. 
Does it match TinyASR? 

Almost. We ran the same 10 minute recording (608 s) through both: 

| Mode | tinyasr.blood | TinyASR | Difference |
|---|---|---|---|
| Cut at silences | 1,797 words | 1,797 words | 2 commas |
| Live | 1,790 words | 1,790 words | 3 punctuation marks |
| Cut every 20 seconds | 1,749 words | 1,749 words | 4 words | 
The test is one 608 second English recording, on an M4 MacBook with 16 GB. To run the 20 second test yourself: scripts/bench.sh MODEL.tzf FILE.wav . 
Good to know 

Only English is tested. The model also knows Spanish, Italian and Portuguese. 
For clips of a few seconds, TinyASR itself is faster, because starting the GPU takes about 0.2 s. 
Intel Macs, Linux and Windows are not supported. 
Why it is fast 

Most of TinyASR's time goes into the encoder, the part that turns sound into something the rest of the model can read. TinyASR runs it on the CPU. We rebuilt it for the Mac GPU, in Blood with Metal kernels written by hand. 
Build from source 

You need Blood 0.0.26 and the Xcode command line tools. 
git clone https://github.com/mahimairaja/tinyasr.blood && cd tinyasr.blood
blood build --release -o tinyasr-blood 
If you change kernels.metal , run scripts/embed_kernels.sh before you build. 
Credits 

Speech model and original engine: TinyASR by dkaraush, Apache-2.0. The model is not retrained or changed, and our code is a port of its Rust source. It was trained mainly on YODAS v3 , CC BY 3.0. 
Silence detection: Silero VAD , MIT. 
Metal bridge: adapted from whisper.blood , itself from llama.blood , by Hemant, MIT. 
This engine: Apache-2.0. All notices are in NOTICE . 
This is an independent project, not affiliated with the TinyASR authors. 

About 
TinyASR's model in Blood and Metal - 190x Faster than realtime ( GPU Version ) 
huggingface.co/mahimairaja/tinyasr.blood 
Topics 
apple-silicon asr blood gpu macos metal offline on-device speech-recognition speech-to-text tinyasr transcription voice-activity-detection 
Resources 
Readme 
Apache-2.0 license 
Activity 

Stars 
251 stars 
Watchers 
1 watching 
Forks 
12 forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Contributors 

Languages
