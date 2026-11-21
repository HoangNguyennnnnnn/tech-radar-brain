---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/FlashML-org/FreeVideo
---

# FlashML-org/FreeVideo

> Nguồn: https://github.com/FlashML-org/FreeVideo

Make videos on the computer you already own. FreeVideo runs MiniMax H3 in as little as 8 GB of VRAM and 16 GB of RAM, and adapts its acceleration path to your hardware. 
 
 | Windows | macOS | Linux | Community Results | Gallery | Discord | QQ Group | WeChat Group | 
 English · 中文 
 Make videos on the computer you already own. Powered by Video DeltaNet (VDN) , FreeVideo runs MiniMax H3 in as little as 8 GB of VRAM and 16 GB of RAM, with acceleration adapted to your hardware. 
 https://github.com/user-attachments/assets/ecda7d0d-7fbe-4e0c-8c29-8f3315bafc15 
 More clips and the four quality levels side by side in the gallery → 
 News 
 2026-11-10 · v0.5.0 : H3 Image. Pictures up to 16 MP locally, from 8 GB of VRAM. 
 2026-10-13 · v0.4.0 : AI agents, minute-long videos and an editing view. Let an AI agent such as Claude Code or Codex make videos on its own, generate videos over a minute long, and edit them on a timeline. 
 2026-10-07 · v0.3.2 : preview first. See a half-resolution preview first and finish only the videos you like. 
 2026-10-07 · v0.3.0 : a faster int8 model. GeForce and RTX 30-series cards switch to int8; an RTX 3090 makes a 5-second video about 2.3x faster. 
 2026-10-06 · Gallery is live. Watch 20-second clips made with FreeVideo, and the four quality levels side by side. 
 2026-10-06 · v0.2.3 : videos carry their workflow. Drop a FreeVideo video onto the ComfyUI canvas to restore its prompt, seed and settings. Earlier videos can get theirs too. 
 2026-10-05 · v0.2.0 : four quality levels. Choose Light, Medium, High or Max for each video; higher levels give higher quality but take longer. Results can be exported as sharing images or videos with the generation time and GPU. 
 2026-10-05 · v0.1.2 : FreeVideo on Mac. Apple silicon Macs generate MiniMax H3 videos locally (preview). 
 2026-10-03 · Community LoRAs. Use MiniMax H3 LoRAs right in your workflow. See examples . 
 2026-10-02 · FreeVideo is open source. MiniMax H3 on consumer GPUs with as little as 8 GB of VRAM. 
 About 
 FreeVideo is a local inference engine for MiniMax H3 on consumer GPUs, built on OpenVDN 's 8-step VDN-H3 model with Video DeltaNet 's hybrid attention. 
 It coordinates VRAM, system memory and disk, adapting weight placement, compute precision and attention kernels to the available hardware. FreeVideo runs as a ComfyUI plugin, with launchers for Windows, macOS and Linux. Its core features include: 
 Hardware-adaptive execution : Chooses the weight format for each GPU, int8 on GeForce and RTX 30-series cards and FP8 on workstation and datacenter cards, and automatically probes the available attention kernels. 
 Low-memory inference : Weight streaming, asynchronous prefetching and chunked computation keep peak memory low, enabling inference with as little as 8 GB of VRAM and 16 GB of RAM. 
 Multimodal inputs : Text prompts, first and last frames, and image, video and audio references. 
 Community LoRAs : Use MiniMax H3 LoRAs in your workflow. See examples . 
 ComfyUI integration : A dedicated creative workspace inside ComfyUI that supports two-pass sampling and batch generation and keeps a history of past creations. For finer control, switch to the node view to add LoRAs or customize the workflow. 
 One-click deployment : The Windows, Mac and Linux launchers set up ComfyUI, the runtime environment and the models, reuse existing models, and support offline installation. 
 Getting Started 
 Windows 
 Download FreeVideo.exe and run it. 
 Select an existing ComfyUI folder or install a new one. Existing model folders can be added for reuse; missing models are downloaded automatically. 
 Click Install & launch . ComfyUI opens in the browser with the FreeVideo workspace. 
 
 Security software: FreeVideo.exe is code-signed. If security software blocks FreeVideo.exe or quarantines files in the FreeVideo folder, check that the SHA-256 of FreeVideo.exe matches the value on the release page, then restore the files and add the FreeVideo folder to the software's exclusion list. 
 Offline installation: Download the packages from Quark and drag the ZIP files into the launcher without extracting them. A fully offline installation needs the four model packs (video model, text encoder, video & audio decoder, and sampling caches), plus the environment package for a new ComfyUI installation. After importing only the environment package, you can also choose Automatic download for the models (v0.3.12 or newer). The audio reference cache is optional and is used only when a reference includes audio. 
 macOS (Apple silicon preview) 
 Download FreeVideo-Mac-arm64.dmg , open it and drag FreeVideo.app into Applications . 
 Open FreeVideo, then select an existing ComfyUI folder or install a new one. Existing model folders can be added for reuse; the runtime environment and missing models are downloaded automatically. 
 Click Install & launch . ComfyUI opens in the browser with the FreeVideo workspace. 
 This preview has been tested on an M5 Mac with 24 GB of unified memory. See the Mac guide for generation times and memory. 
 The Mac preview isn't notarized by Apple yet, so macOS blocks it the first time you open it. Download it only from the Releases page, then check the file and approve it as described in the Mac guide . This approves FreeVideo only; your other security settings stay as they are. 
 Existing ComfyUI 
 Install FreeVideo as a custom node: 
 cd ComfyUI/custom_nodes
git clone https://github.com/FlashML-org/FreeVideo.git Restart ComfyUI, open Workflow → Browse Templates → FreeVideo → FreeVideo-All-in-One , and complete the setup in FreeVideo Settings . 
 To update, run git pull in custom_nodes/FreeVideo (or update the node in ComfyUI-Manager) and restart ComfyUI. 
 Linux 
 Desktop: Download FreeVideo-Linux-x86_64.AppImage , make it executable and open it, then follow the same steps as on Windows. 
 Terminal or server: 
 git clone https://github.com/FlashML-org/FreeVideo.git && cd FreeVideo
./setup.sh Setup installs FreeVideo, ComfyUI and the models, then opens FreeVideo in the browser. Afterwards, type freevideo to open it again. On a server, connect from your own computer through SSH, or run freevideo server --listen 0.0.0.0 for an access link on your local network. See the Linux guide . 
 More details 
 FreeVideo Adaptive Execution Planner 
 Community results 
 Thanks to the community 
 Support 
 Report bugs in GitHub Issues , or ask questions on Discord , QQ or WeChat . 
 Citation 
 FreeVideo is based on VDN-H3. If you use FreeVideo in your research, please cite the Video DeltaNet paper : 
 @article{xi2026videodeltanet,
 title={Video DeltaNet: A Video-Native Hybrid Attention for Livestream Video Generation},
 author={Xi, Haocheng and Xie, Yiming and Zhao, Hexu and Zhang, Yiwen and Liu, Michael and Creavin, Thomas and Keutzer, Kurt and Li, Xiuyu and Lv, Zhaoyang and Xu, Chenfeng and Feng, Haiwen},
 journal={arXiv preprint arXiv:2609.20744},
 year={2026}
} Team 
 Project Team 
 Bowen Xue · Shuo Yang · Haocheng Xi · Xiaoze Fan · Chenfeng Xu 
 Special Thanks 
 Special thanks to AIwood爱屋研究室 and T8star-Aix for testing the project and providing valuable feedback. 
 Listed in chronological order of participation. 
 Acknowledgment 
 We thank OpenVDN for Video DeltaNet / VDN-H3 and its open-source model weights, training code and inference implementation. 
 We thank Impossible Research for providing computation resources. 
 We also thank MiniMax H3 for the base model and the following projects: ComfyUI , Diffusers , SageAttention , the MiniMax H3 latent upscaler , the H3 text encoder for ComfyUI and Qt for Python . 
 License 
 The code is released under the Apache License 2.0 . The model weights are licensed under the MiniMax H3 Community License , which includes territorial and acceptable-use restrictions.
