---
confidence: low
created: 2026-12-28
published: '2026-12-26T10:37:48Z'
signal: stars 271
source: https://github.com/SSS-Sunshine/QwenDive
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# SSS-Sunshine/QwenDive

> Nguồn: https://github.com/SSS-Sunshine/QwenDive · 📅 2026-12-26T10:37:48Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
14 Commits 
14 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| assets | assets | assets | | |
| client | client | client | | |
| docs | docs | docs | | |
| scripts | scripts | scripts | | |
| server | server | server | | |
| tests | tests | tests | | |
| .env.example | .env.example | .env.example | | |
| .gitattributes | .gitattributes | .gitattributes | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| README.md | README.md | README.md | | |
| README_zh.md | README_zh.md | README_zh.md | | |
| requirements-client.txt | requirements-client.txt | requirements-client.txt | | |
| requirements-server.txt | requirements-server.txt | requirements-server.txt | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

QwenDive is a Windows copilot you can interrupt. Press Alt+D , circle a button, and ask what it does. QwenDive shows an explanation beside it. While a task runs, you can correct the target, say stop, or queue the next step. 

| Advantage | How it works |
|---|---|
| Talk while it works | On-device recognition keeps listening in Chinese and English with mid-sentence partial prefill, auto-scaling up to 8 parallel inference lanes ( QWENDIVE_MAX_LANES ), and shared cross-lane context ( SharedDuplexContext ), so you can ask new questions while another task acts or streams. |
| Windows power-user OS interface | High-level semantic primitives ( click_text via built-in Windows WinRT OCR, window_op , browser_op , system_op / ms-settings:* ), local Start Menu app discovery, dynamic per-app Windows skill playbooks, Alt+Tab-grade foreground activation, and UIPI detection with one-click UAC elevation — teaching unmodified open-weight VLMs to operate Windows reliably. |
| Skip the model for everyday actions | Windows handles shortcuts such as opening local apps/websites, Calculator keypad entry, volume, settings URIs, and scrolling locally. |
| Point to a control | Qwen4 combines 1080p video with the Windows UI Automation tree and native WinRT OCR word-span grounding. Video and control use separate WSS connections on one TCP port, 8151. |
| Continuous input & drag | Bounded keyboard/mouse holds, smooth drag, and relative mouse motion with automatic focus-loss, timeout, and emergency key release. | 
Feedback & regression harness Right-click the orb or tray icon and open Local Feedback to record failures or spoken corrections, inspect recurring issue categories, and export sanitized drafts without raw user payloads. See docs/DESKTOP_FEEDBACK_zh.md . 
Privacy The client starts asleep in the tray. When awake, it streams the screen to your gateway. Microphone audio stays on your PC. Model requests include transcripts, window and control details, speaker scores, and a summary of recent activity. 
Callout preview · Architecture and benchmarks (Chinese) · Multi-lane full-duplex · Timed & relative input · MIT license 
What's New in v0.2.0 

Auto-scaling 8-lane full-duplex & shared context : scales concurrent inference lanes ( 2–8 ) automatically on demand with SharedDuplexContext , mid-sentence speculative prefill, and improved dictation/steering vs parallel-QA routing. 
Windows power-user OS interface (zero fine-tuning) : adds click_text (built-in Windows WinRT OCR word-span centering for visual-only UIs), window_op , browser_op , system_op ( ms-settings:* , 64-bit safe clipboard, Explorer paths), and Prefix-Cache-friendly dynamic per-app skill playbooks. 
Reliable Windows control : Alt+Tab-grade foreground window activation (filters DWM-cloaked / WebView2 helper windows), UIPI elevated-window detection with one-click UAC elevation, local app catalog discovery, and an on-device feedback harness (137 automated tests passing on Windows & Linux). 
Performance 

In project tests, transcription took 80–240 ms on a Windows laptop CPU. A warm 1080p planning step took 550–1,100 ms on two 48 GB RTX 4090 GPUs. These are per-stage measurements. Network and task complexity also affect response time. 
Quick start 

Clone the repository on both machines and run the following steps from the project root with Python 3.10–3.12. 
git clone https://github.com/SSS-Sunshine/QwenDive.git cd QwenDive 
Linux server 

Install a Qwen4-compatible vLLM separately. The launcher loads weights from Hugging Face by default. Set MODEL_PATH to use a local copy. 
cp .env.example .env # Set a strong random QWENDIVE_TOKEN in .env pip install -r requirements-server.txt
./server/scripts/serve_qwen4_vlm.sh 0,1 8145 2 32768 # Start the gateway in a second terminal from the repository root ./server/scripts/start_gateway.sh 8151 0.0.0.0 
Windows 10 / 11 · PowerShell 

Copy-Item .env.example .env # In .env, replace YOUR_SERVER_HOST and set the same QWENDIVE_TOKEN pip install - r requirements - client.txt
winget install Gyan.FFmpeg
python scripts / download_models.py
.\client\ start_qwendive.bat 
Click the tray icon to wake or sleep. Right-click for listening and approval settings. Press Esc to clear annotations or stop an action, or move the pointer to the top-left corner to stop. 
Acknowledgments 

Qwen · vLLM · XGrammar · sherpa-onnx · SenseVoice · Silero VAD · 3D-Speaker · OpenAI Skydive · MiniSkydive · OpenSkydive · FlashCUA · Agent S2 · StructAgent 
Star History 

About 
Full-duplex edge-speech + vision + Windows UIA desktop co-pilot powered by Qwen4-35B-A3B-FP8 
Topics 
computer-use-agent desktop-agent desktop-copilot full-duplex multimodal qwen sensevoice speech-to-speech vllm voice-assistant windows-uia 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Activity 

Stars 
271 stars 
Watchers 
2 watching 
Forks 
45 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages