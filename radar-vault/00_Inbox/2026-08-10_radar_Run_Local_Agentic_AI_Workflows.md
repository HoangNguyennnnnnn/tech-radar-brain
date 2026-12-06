---
confidence: low
created: 2026-08-10
published: '2026-08-10T19:48:05Z'
source: https://developer.nvidia.com/blog/run-local-agentic-ai-workflows-with-metas-muse-glimmer-on-nvidia/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Run Local Agentic AI Workflows with Meta’s Muse Glimmer on NVIDIA

> Nguồn: https://developer.nvidia.com/blog/run-local-agentic-ai-workflows-with-metas-muse-glimmer-on-nvidia/ · 📅 2026-08-10T19:48:05Z

Top Stories 

Run Local Agentic AI Workflows with Meta’s Muse Glimmer on NVIDIA 
Aug 10, 2026 
By Rajath Narasimha and Sachin Beldona 

Discuss (1) 

L 
T 
F 
R 
E 

AI-Generated Summary 
Muse Glimmer is a 30B open-weight dense model with a 120K+ context window built for local AI agentic work. 
The dense architecture activates every parameter for each token, delivering reliable instruction following, long-context coherence, predictable latency, and fewer failure modes for multi-step agentic workloads. 
NVIDIA Tensor Core architecture accelerates Muse Glimmer to over 20K tokens per second on a single GPU, enabling real-time agentic inference fully on device at full context length. 
The model fits within the VRAM of a single NVIDIA GPU, eliminating the need for model sharding, CPU offloading, or external endpoints across GeForce RTX 5090, DGX Spark, DGX Station, and Jetson platforms. 
Developers can post-train Muse Glimmer using NeMo AutoModel for full SFT and LoRA fine-tuning with native Hugging Face checkpoint support. 
Next Steps 
Download the Muse Glimmer weights from HuggingFace and deploy using SGLang or vLLM inference recipes. 
Pull the downloadable NIM for a production-ready container on any NVIDIA GPU-accelerated platform. 
Try the hosted endpoint on build.nvidia.com for instant access. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Meta returns to the open source ecosystem with the release of Muse Glimmer, a 30B open-weight dense model with a 120K+ context window built for local AI agentic work. 
Optimized to run across a range of NVIDIA edge, desktop, and workstation AI platforms, Muse Glimmer delivers 20K tokens/sec on a single GPU, enabling always-on agents to process data locally and execute complex, multi-step workflows. 
Built for long-running agents, not just conversations 
Most LLMs are optimized for chat , prioritizing single-turn interactions and fast time to first token—but agentic workloads demand a different approach. An agent scaffolding a software project, revising documentation, or managing a knowledge base may execute several sequential tool calls in a single session, while requiring a level of reliability, consistency, long-context coherence, and sustained throughput that chat-first models aren’t built for. 
Muse Glimmer uses a dense architecture that activates every parameter for each token it processes, with no routing, expert selection, or variance across token pathways. As a result, it excels at agentic workloads that demand reliable instruction following, long-context coherence, predictable latency, and fewer failure modes. 
Figure 1. Overview of the Muse Glimmer dense model architecture compared to MoE architecture 
Privacy by design across local hardware 
Agentic workflows involving personal files, communications, credentials, and proprietary documents require inference that never leaves the machine. Muse Glimmer hits an optimal balance. It’s large enough for complex multi-step reasoning, but small enough to fit within the VRAM of a single NVIDIA GPU, with no need for model sharding, CPU offloading, or using external endpoints. 
NVIDIA Tensor Core architecture accelerates exactly this compute pattern, enabling real-time agentic inference fully on device at full context length. 
NVIDIA GeForce RTX 5090 pairs 32 GB of VRAM with fifth-generation Tensor Cores, bringing Muse Glimmer to local developer devices, keeping proprietary code on device, and eliminating per-token inference cost. 
NVIDIA DGX Spark brings workstation-class performance and enterprise agentic pipelines into a compact system. NVIDIA NVLink provides high-speed access to memory, and NVIDIA NIM containers make local Muse Glimmer deployment a one-command operation. 
NVIDIA DGX Station brings rack-scale Blackwell Ultra compute to on-prem enterprise environments for teams operating under air-gap mandates or compliance frameworks where cloud inference isn’t an option. 
NVIDIA Jetson extends local Muse Glimmer inference to the edge, enabling robotics, industrial automation, and embedded systems, where network isolation is a hard requirement, and every inference decision must happen at the point of action. 
Optimized Muse Glimmer Performance on NVIDIA Blackwell Ultra 
On NVIDIA Blackwell Ultra, Muse Glimmer delivers over 20K tokens/sec/GPU at BF16/NVF4 precision, with the throughput-interactivity curve showing the 30B dense architecture sustaining high concurrency without the routing overhead of MoE models. 
A single Blackwell Ultra handles the full model in VRAM with headroom for large KV cache buffers, making it well-suited for high throughput and low latency that developers need to run always-on agents entirely on local infrastructure. 
Figure 2. Muse Glimmer performance on NVIDIA Blackwell Ultra throughput at BF16 precision 
Building and fine-tuning agentic use cases 
Run NVIDIA NemoClaw in a secure OpenShell environment to create long-running personal assistants powered for tasks like code generation, personal assistant, autonomous support, and more. 
Figure 3. Muse Glimmer running locally with the NemoClaw agent harness in a governed sandbox, served by vLLM on DGX Spark 
Developers can further post-train the model using the NVIDIA NeMo AutoModel with high-throughput efficiency, which is a fine-tuning library for native Hugging Face checkpoint support with no model conversion requirements. 
It enables full SFT and LoRA fine-tuning out of the box, optimized for rapid experimentation on NVIDIA GPUs, including DGX Spark. Developers can also perform reinforcement learning with NeMo RL, with sample recipes and reference accuracy validation curves . 

Video 1. Run NeMoClaw and vLLM on DGX Spark Flexible deployment paths for Muse Glimmer 
NVIDIA supports multiple inference stacks to meet a variety of developer needs. 
SGLang and vLLM provide open-source inference recipes for developers who require deeper control over performance on the NVIDIA accelerated platform. 
It’s also available as a downloadable NVIDIA NIM , a prebuilt, optimized inference container that auto-selects runtime configuration and serving setup, so teams can focus on building and scaling agents. 
Get started with Muse Glimmer and local AI agents 
To get started, download Muse Glimmer weights from Hugging Face and deploy using the inference recipes above, or pull the downloadable NIM for a production-ready container on any NVIDIA GPU-accelerated platform. To call a hosted endpoint instantly, try it on build.nvidia.com. For edge deployments on Jetson, explore the Jetson AI Lab. 

Discuss (1) 

Tags 

Agentic AI / Generative AI | Data Center / Cloud | Edge Computing | General | Blackwell | Jetson | RTX GPU | Beginner Technical | News | DGX Spark | DGX Station | featured | NemoClaw 

About the Authors 

About Rajath Narasimha 
Rajath Narasimha is a senior product marketing manager at NVIDIA, driving the GTM strategy for foundation models and generative AI safety. Previously, he held product management and marketing roles for over a decade, building and launching HPC/AI, data center, and cloud products at leading semiconductor companies. He holds a master's degree in Electrical and Computer Engineering from San Francisco State University. View all posts by Rajath Narasimha 

About Sachin Beldona 
Sachin Beldona is an engineer on the AI platform software team at NVIDIA, focusing on frameworks for LLM inference and libraries for LLM training. Sachin holds a M.S. in machine learning from Carnegie Mellon University, and a B.S. in computer science from University of Texas at Austin where he specialized in artificial intelligence and machine learning. Before joining NVIDIA Sachin worked at Capital One in the Financial Services AI Labs, working on agentic AI solutions for financial services customers. View all posts by Sachin Beldona 

Comments