---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/whats-new-for-game-developers-directx-shader-model-6-10-and-rtx-mega-geometry/
published: "2026-12-14T23:17:01Z"
---

# What’s New for Game Developers: DirectX Shader Model 6.10 and RTX Mega Geometry

> Nguồn: https://developer.nvidia.com/blog/whats-new-for-game-developers-directx-shader-model-6-10-and-rtx-mega-geometry/ · 📅 2026-12-14T23:17:01Z

Content Creation / Rendering 
What’s New for Game Developers: DirectX Shader Model 6.10 and RTX Mega Geometry 
Dec 15, 2026 
By Phillip Singh 

Discuss (0) 

L 
T 
F 
R 
E 

This roundup covers three updates for game developers working with neural rendering and detailed environments. Microsoft’s DirectX Agility SDK 1.621 makes DirectX Linear Algebra generally available in Shader Model 6.10, enabling neural network operations in High-Level Shader Language (HLSL) shaders on NVIDIA RTX GPUs. NVIDIA WaveWorks 2.2 is now open source, and a look inside Gears of War: E-Day shows how The Coalition and NVIDIA use RTX Mega Geometry to bring full-detail Nanite meshes into ray-traced shadows and reflections. 
Accelerate neural network inference and training in HLSL 
DirectX Linear Algebra (LinAlg), first previewed in April , combines Cooperative Vectors and WaveMMA in one HLSL API. It hardware-accelerates the vector-matrix and matrix-matrix operations that neural networks are built on, so networks can be evaluated and trained directly in shaders. In its Evolve benchmark, Traverse Research uses the API to evaluate a neural radiance cache directly in a shader. The network estimates how light bounces through a scene to enable highly realistic lighting. 
Support for the released API will be available through NVIDIA RTX Kit , which already use LinAlg in preview. The RTX Neural Shading SDK (RTXNS) uses the API to train and evaluate small neural networks directly in shaders. The networks learn to reproduce complex material shaders and textures. With its new release, the RTX Neural Texture Compression (NTC) SDK extends compression, which was previously CUDA-only, with a platform-independent LinAlg path. Compression trains a small network on all of a material’s textures, and the shaders that sample those textures run the network through LinAlg to decode them, which reduces texture memory. 
Nsight Graphics supports LinAlg capture and replay with preview Agility SDK 1.721. 
To try DirectX Linear Algebra on any NVIDIA RTX GPU, sign in with an NVIDIA Developer Program account to download the developer driver . 
WaveWorks 2.2 is now open source 
Figure 1. NVIDIA WaveWorks 2.2 sample showing simulated ocean waves rendered under low-angle sunlight 
NVIDIA has released WaveWorks 2.2 as open-source software under the MIT license, including the simulation library and sample project. The update modernizes the build and adds a CPU backend for wind waves, water-surface readbacks for buoyancy and gameplay, and a refreshed local-waves simulation for wakes and splashes. The sample includes D3D12 and Vulkan executables, setup instructions, and an integration guide; third-party dependencies retain their original licenses. 
Access WaveWorks on GitHub: https://github.com/NVIDIA-RTX/WaveWorks 
RTX Mega Geometry in Gears of War: E-Day 
In Unreal Engine 5, Nanite can draw a shelf full of bottles while the ray tracer sees a simpler version of the same scene. This causes the nanite fallback mesh of this bottle to have reduced or completely missing ray-traced shadows or not appear in a reflection. For Gears of War: E-Day , The Coalition and NVIDIA used RTX Mega Geometry to trace rays against the detailed full resolution Nanite meshes that players see on screen. 

In episode 25 of the Level Up with NVIDIA webinar series, engineers from The Coalition and NVIDIA explain how they integrated RTX Mega Geometry into Gears of War: E-Day , things they’ve learned, and optimizations that were made. 

Video Caption 1: Level Up with NVIDIA, Episode 25: Gears of War: E-Day and RTX Mega Geometry Resources for game developers 
Check out the full list of game developer resources and stay up to date with the latest NVIDIA game development news. 
Subscribe to our newsletter (select Gaming as your industry) 
Follow us on X , LinkedIn , Facebook , and YouTube 
Join our Discord community 

Discuss (0) 

Tags 

Content Creation / Rendering | Gaming | Nsight Tools - Graphics | RTX GPU | RTX Kit | Intermediate Technical | Announcement | Ray Tracing / Path Tracing | Unreal Engine 

About the Authors 

About Phillip Singh 
Phillip Singh is a senior developer marketing manager at NVIDIA, specializing in games and consumer AI. He is dedicated to empowering the next generation of game developers through neural rendering and AI graphics technology. Phillip earned his master's in business administration from the Santa Clara University Leavey School of Business. View all posts by Phillip Singh 

Comments
