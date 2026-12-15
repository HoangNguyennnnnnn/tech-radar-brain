---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Anjok07/ultimatevocalremovergui
---

# Anjok07/ultimatevocalremovergui

> Nguồn: https://github.com/Anjok07/ultimatevocalremovergui

GUI for a Vocal Remover that uses Deep Neural Networks. 
Ultimate Vocal Remover 6 

About 
Ultimate Vocal Remover (UVR) separates a song into its parts, such as vocals, instrumental, drums and bass. It uses state-of-the-art AI models and runs entirely on your own computer. It's free and open source. 
UVR6 is a complete rewrite of UVR5. It has a new interface, a Download Center with models from across the community, new networks, new Audio Tools, and a Finished Results window where you can listen to your stems and mix them before you save them. 
Support the Project Donate 

What's New 
A New Interface. Rebuilt from the ground up, with themes and accessibility options built in. 
Finished Results. Listen to your stems, mute and solo them, and mix them before you save anything. Practice mode lets you loop a part and change its key. 
A New Download Center. Every model in one table. Sort it, search it, and see what each model is for before you download it. 
New Architectures. BS-Roformer, Mel-Band Roformer, SCNet, Bandit, Apollo and more, next to MDX-Net, VR and Demucs. 
Ensemble With Model Weights. Run several models on the same song, blend their results, and let one model count more than the others. 
Audio Tools. Fourteen tools in one place, from Time Stretch and Matchering to AutoMashup and Audio to MIDI. 
More Graphics Cards. NVIDIA cards from the GTX 900 series up to the RTX 50 series, AMD Radeon, and Intel Arc. 
Spanish and French. The whole app, the Help Guide included. 
A Command Line Tool. UVR_CLI.exe separates songs from a script, without opening the window. 
Download for Windows 
UVR6 needs a 64-bit version of Windows 10 or Windows 11. All downloads are on the release page . Pick the installer that matches your graphics card: 

| Installer | Graphics Cards |
|---|---|
| UVR6 | NVIDIA GeForce GTX 900 series up to RTX 40 series. Also the one to pick if your computer has no supported graphics card. UVR then runs on the processor. |
| UVR6 for RTX 50 Series | NVIDIA GeForce RTX 50 series |
| UVR6 for AMD Radeon | AMD Radeon RX 7000 and RX 9000 series |
| UVR6 DirectML | Older AMD Radeon cards (RX 400 up to RX 6000 series) and Intel Arc | 
Please Note: 
If you pick an installer that doesn't match your card, Setup tells you which one does before anything is installed. 
One model comes with every installer, so you can separate a song right away. You download the others you want from the Download Center inside UVR6, so plan for extra disk space. 
Please only download UVR from this page or from ultimatevocalremover.com . Those are the only official downloads. 
Mac and Linux 
Windows: available now. 
Mac: follows shortly after. 
Linux: coming after the Mac version. 
Looking for UVR5? 
UVR v5.6 is still available for anyone who wants to keep using it. You can have UVR5 and UVR6 installed side by side. Installing UVR6 does not remove or change UVR5. 
UVR v5.6 downloads for Windows, Mac and Linux 
UVR v5.6 source code 
Learn More 
The Help Guide inside UVR6 has been greatly extended. It explains every option: what it does, when to use it, and what to pick when you're unsure. That's why this page doesn't repeat it. To open it, click the question mark button in UVR6 or press F1. You can also hover over any option for a short description. 
Installation : which installer to pick, the Windows warning, and your first start. 
Features : a short tour of what UVR6 can do. 
Audio Tools : the fourteen tools, and how to get the Audio to MIDI model. 
Command Line : every UVR_CLI command, with examples. 
Troubleshooting : the logs, GPU Safe Mode, and how to report an issue. 
Building From Source : for developers. 
License 
The Ultimate Vocal Remover code is MIT-licensed . 
Please Note: 
The MIT license covers the UVR code only. It does not cover the libraries, programs, fonts, networks or models that UVR brings together. Each of those keeps its own license, set by its own authors. You can find every one of them, with their authors and licenses, in THIRD_PARTY_NOTICES.md . 
The MIT license covers the code, not the name. The names Ultimate Vocal Remover , UVR , UVR5 and UVR6 , and the UVR logo, are not licensed for anyone else to use. You're welcome to build on the code, but please don't use these names or the logo for your own app, website, service or download page, or in any way that suggests it's official or made by us. 
The models in the Download Center come from many people across the community. Please check each model's license before using it in your own work, and credit its authors. 
For all third-party application developers who wish to use UVR's code or models, please honor the MIT license by providing credit to UVR and its developers. 
Credits 
Core Developer 
Anjok07 

⭐ Special Thanks 
aufr33 : co-developed UVR5 and trained many of the models UVR is known for. UVR wouldn't be what it is without aufr33. 

Testers 
Thank you to everyone who tested UVR6 before its release, starting with becruily and isling. 

UVR5 Credits 
ZFTurbo : created and trained the MDX23C models. 
DilanBoskan : your contributions at the start of this project were essential to the success of UVR. Thank you! 
Bas Curtiz : designed the official UVR logo, icon, banner and splash screen, for UVR5 and UVR6. 
tsurumeso : developed the original VR Architecture code. 
Kuielab & Woosung Choi : developed the original MDX-Net AI code. 
Adefossez & Demucs : developed the original Demucs AI code. 
KimberleyJSN : advised and aided the implementation of the training scripts for MDX-Net and Demucs. Thank you! 
Hv : helped implement chunks into the MDX-Net AI code. Thank you! 

Networks and Research UVR6 runs these networks. Thank you to their authors. 
vocal-remover (VR Architecture) : tsurumeso 
KUIELab MDX-Net : KUIELab and Woosung Choi 
Demucs : Alexandre Defossez and Meta Platforms, Inc. 
Music Source Separation Training : Roman Solovyev (ZFTurbo). The training and reference code for MDX23C, Roformer, SCNet and Bandit. 
BS-RoFormer and Mel-Band RoFormer : Phil Wang (lucidrains), after the papers by ByteDance 
SCNet : Weinan Tong (starrytong) and co-authors 
Bandit : Karn N. Watcharasupat 
Bandit v2 : Karn N. Watcharasupat, Chih-Wei Wu and Iroro Orife 
Dynamic Band Splitting (DBS-BSRNN) : Kai Li (JusperLee) 
SubRoformer : ArchiMickey 
Music source separation (ViT Mel RoFormer reference) : Qiuqiang Kong 
Apollo : Kai Li (JusperLee) 
MedleyVox : Chang-Bin Jeon and co-authors 
AudioSR : Haohe Liu and co-authors 
UniverSR : Woongjib Choi and co-authors 
Historical recordings denoiser : Eloi Moliner and Vesa Välimäki 
Matchering : Sergree 
MuScriptor : Simon Rouard, Michael Krause, Axel Roebel, Carl-Johann Simon-Gabriel and Alexandre Defossez 
Model Authors The Download Center offers models from these authors. Thank you for sharing your work. 
ZFTurbo : the MDX23C, SCNet and BS-Polarformer models, MVSep, and the training code many of the newer networks follow. 
viperx: BS-Roformer and Mel-Band Roformer vocal models. 
Kimberley Jensen : Kim Vocal 1 and 2, Kim Inst and MelBand Roformer Kim. 
unwa : BS-Roformer and Mel-Band Roformer models. 
Gabox : Mel-Band Roformer models. 
jarredou: DrumSep, with aufr33. 
anvuew : BS-Roformer karaoke and dereverb models. 
gilliaan : the Duality and Stereoize models. 
wesleyr36: the phantom centre and similarity models. 
Lambda001 : BS-Polarformer solo voice models. 
XLANCE Lab : the xlance MSR models. 
GiantAILab : BS-Roformer Karaoke 3 Stem. 
FoxJoy: de-echo, de-reverb and denoise models. 
drypaint: VR6 bass and soprano models. 
aname: SCNet Huge 4 Stem. 
Cyru5 : MedleyVox vocal weights. 
pitbulldale305 : a UniverSR checkpoint for EDM. 
Contributing 
For anyone interested in the ongoing development of Ultimate Vocal Remover , please send us a pull request, and we will review it. 
This project is 100% open source and free for anyone to use and modify as they wish. 
We only maintain the development and support for the Ultimate Vocal Remover application itself. Models from the community are supported by their own authors. 
Development History 
The development update that led up to UVR6 is in Issue 2399 . 
References 
[1] Takahashi et al., "Multi-scale Multi-band DenseNets for Audio Source Separation", https://arxiv.org/pdf/1706.09588.pdf
