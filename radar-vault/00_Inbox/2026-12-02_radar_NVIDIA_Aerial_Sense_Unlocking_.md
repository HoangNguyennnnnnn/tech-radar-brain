---
confidence: low
created: 2026-12-02
published: '2026-12-01T19:08:45Z'
source: https://developer.nvidia.com/blog/nvidia-aerial-sense-unlocking-high-fidelity-sensing-in-cellular-networks/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# NVIDIA Aerial Sense: Unlocking High-Fidelity Sensing in Cellular Networks

> Nguồn: https://developer.nvidia.com/blog/nvidia-aerial-sense-unlocking-high-fidelity-sensing-in-cellular-networks/ · 📅 2026-12-01T19:08:45Z

Networking / Communications 
NVIDIA Aerial Sense: Unlocking High-Fidelity Sensing in Cellular Networks 
Dec 01, 2026 
By Cindy Goh , CC Chong , Chris Dick , Davide Villa , Russell Ford and Mauro Belgiovine 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
NVIDIA Aerial Sense provides an open, programmable platform that combines radio data access, GPU-accelerated signal processing, and AI sensing algorithms to turn AI-RAN infrastructure into high-fidelity sensing platforms. 
Four entry points for developers include UE sensing with the programmable CUDA-accelerated software UE and uApp framework, DU sensing using the dApp framework and E3 interface exposing over 85 RAN data streams, multimodal sensing fusing RF with camera and EO/IR data on NVIDIA Holoscan, and RU sensing accessing raw time-domain IQ samples near the antenna. 
GPU-accelerated range-Doppler processing achieves approximately 2.4 ms per map on NVIDIA DGX Spark and 1.6 ms on NVIDIA GH200 Grace Hopper Superchip, delivering 11x and 17x speedups versus a CPU baseline. 
The NeuralMTI algorithm in NVIDIA Aerial ISAC SDK 1.1 improves detection accuracy by 41.2%, reduces false detections by 60.7%, and lowers clutter power by 85x compared with traditional ISAC approaches. 
Measured ISAC datasets captured with the dApp framework are available on Hugging Face for replay with E3 Agent Standalone, and NVIDIA Aerial Omniverse Digital Twin runs real-time DU and UE workloads for algorithm evaluation before hardware deployment. 
Next Steps 
Explore the NVIDIA Aerial ISAC SDK to build and test sensing dApps with sample applications and the NeuralMTI library. 
Use the E3 Agent Standalone to develop and evaluate dApps without a live RAN. 
Join the NVIDIA 6G Developer Program for updates on UE, multimodal, and RU sensing tools. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Cellular networks continuously exchange radio signals with devices. Those signals also reflect off vehicles, buildings, and moving objects. Integrated sensing and communication (ISAC) is a wireless technology that uses this information to add sensing capabilities to wireless infrastructure, enabling 5G networks to detect and track objects. 
Developers can use these sensing capabilities to build applications for collision warnings, industrial automation, and other spatially aware services, while potentially reducing reliance on dedicated sensing hardware. AI can help distinguish objects of interest from background reflections and interference. Applied to radio-frequency (RF) sensing, AI can improve detection and clutter suppression. Depending on deployment conditions, these improvements can increase positioning accuracy and sensing resolution and provide more reliable inputs for applications. 
Developing ISAC applications requires access to radio measurements, programmable interfaces, sensing algorithms, and repeatable evaluation tools to translate sensing concepts into working systems. Part of the NVIDIA AI Aerial portfolio , NVIDIA Aerial Sense is an open, programmable platform that brings together radio data access, GPU-accelerated signal processing, and AI sensing algorithms to turn AI radio access network (AI-RAN) infrastructure into high-fidelity sensing platforms. 
Aerial Sense offers four entry points for sensing applications: user equipment (UE) sensing, distributed unit (DU) sensing, multimodal sensing, and radio unit (RU) sensing. This post explains each approach, examines signal-processing and AI sensing results, and outlines how developers can use recorded data and sample applications to get started. 
Four entry points for developers 
Each sensing level provides access to different measurements and processing capabilities, depending on the available data source. Figure 1 shows the four levels and their connections to physical and digital twin platforms. 
Figure 1. Four sensing levels with Aerial Sense, connecting physical and digital twin platforms for iterative development 
Level 1: Programmable sensing on the UE 
The NVIDIA Aerial UE reference implementation provides a programmable NVIDIA CUDA-accelerated software UE. It combines a GPU-accelerated physical layer with OpenAirInterface (OAI) upper layers. The UE application, or uApp, framework exposes downlink (DL) in-phase and quadrature (IQ) samples, reference signals, and per-slot telemetry to custom user-space applications. 
A uApp is the UE-side counterpart of a distributed application, or dApp. By processing DL signals that the UE already receives, a uApp can observe the radio environment without dedicated sensing transmissions or changes to the network. Developers can use these measurements to explore interference detection, channel characterization, and sensing algorithms on the UE. 
Figure 2. Software UE implementation for a uApp running interference detection 
The current sample application focuses on interference detection and avoidance. It uses DL measurements to identify interference, which can help the UE maintain a reliable connection. 
The reference implementation has been tested on NVIDIA DGX Spark, NVIDIA Jetson Thor, and NVIDIA Jetson Orin with Universal Software Radio Peripheral (USRP) software-defined radios. It is available to early-access users, with a public release planned for early 2027. 
Highway 9 Networks used the NVIDIA CUDA-accelerated UE and uApp framework to showcase an interference-aware adaptation of a humanoid robot’s 5G connection. A uApp on the robot reported interference measurements to the radio access network (RAN), providing visibility into radio conditions that network-side measurements alone might miss. The RAN used these reports for inter-cell interference coordination (ICIC), blanking physical resource blocks (PRBs) affected by interference, while link adaptation adjusted modulation and coding to match the measured conditions. Together, these capabilities showed how a connected UE could act as a sensor for the network, helping maintain a reliable connection as the robot moved through changing radio environments in the physical world. 
Level 2: Exposing sensing data from the DU 
At the DU, developers can use the open-source NVIDIA Aerial dApp framework , NVIDIA Aerial ISAC SDK , and published datasets to build sensing applications from measurements produced by the RAN. 
A dApp runs alongside the DU software. Through the E3 interface, the dApp framework exposes more than 85 RAN data streams, including IQ samples, channel estimates, and metadata from the physical uplink shared channel (PUSCH) and sounding reference signal (SRS). 
Developers can use these streams to explore range-Doppler processing, positioning, and AI-based clutter suppression. The E3 Agent Standalone tool helps developers build and test dApps without a live RAN. NVIDIA Aerial, OAI, and OCUDU—an open source centralized and distributed unit project—implementations share the E3 design, so dApps written once can run on any of them. 
NVIDIA Aerial ISAC SDK 1.1 includes two sample dApps: one for single-UE sensing and one for multi-UE detection with multistatic tracking. It also includes a sensing library, the Neural Moving Target Indication (NeuralMTI) algorithm, simulation notebooks, and datasets. 
GPU-accelerated range-Doppler processing 
Range-Doppler processing organizes signal returns by delay and Doppler shift. These measurements can support estimates of target distance and motion. 
Their interpretation depends on the sensing geometry. In a bistatic or multistatic system, where transmitters and receivers can occupy different locations, converting delay and Doppler into position and velocity requires accounting for those locations. 
Initial validation of the GPU-accelerated range-Doppler pipeline produced the following results: 

| Platform | Processing time per range-Doppler map | Speedup vs. CPU baseline |
|---|---|---|
| NVIDIA DGX Spark | Approximately 2.4 ms | 11x |
| NVIDIA GH200 Grace Hopper Superchip | Approximately 1.6 ms | 17x | 
Table 1. Range-Doppler processing time and speedup compared with the same pipeline on a CPU Suppressing clutter with AI 
Strong reflections from stationary objects can obscure weaker returns from moving targets. Clutter suppression reduces these unwanted components while retaining the information needed for detection and tracking. 
Aerial Sense includes NeuralMTI, a neural network for clutter suppression and denoising that separates target reflections from background clutter to support detection and tracking. Simulation results demonstrate, on average, a 41.2% improvement in detection accuracy, 60.7% fewer false detections, and 85x lower clutter power than traditional ISAC approaches. 
Level 3: Combining RF with other sensing modalities 
RF sensing and other sensing modalities provide complementary information about the physical environment. The multimodal sensing reference design is not yet available. 
Cellular RF enables wide-area detection, range, and velocity, and continues working in darkness, fog, rain, and clutter. Cameras and electro-optical (EO) and infrared (IR) sensors add visual detail to classify, segment, and identify what RF finds. Combining the two can improve detection and help classify, segment, and identify objects, including in challenging conditions such as low light, weather, occlusion, and dense urban environments. Depending on the sensors and conditions, the combined data may also reduce false alarms. 
The multimodal architecture in Aerial Sense brings RF and non-RF streams into a shared processing environment on NVIDIA accelerated computing, built on NVIDIA Holoscan 5. Holoscan Sensor Bridge brings camera and other sensor data into GPU memory over Ethernet alongside the RF data. Holoscan Modules provide reusable camera capture, vision, and NVIDIA TensorRT inference operators. NVIDIA Cosmos Vision AI runs camera detection and classification. Holoscan SDK 5.0 then fuses RF tracks with camera detections in a single graph, with typed ports and graph compilation to validate the pipeline before hardware testing. The initial implementation uses late fusion, processing RF and camera data independently before combining their outputs into a unified set of tracks for detection, classification, and tracking. 
Figure 3. Multimodal sensor fusion with Aerial Sense and Holoscan SDK 
Booz Allen’s Vision SI Edge Fusion uses Aerial Sense to combine EO, IR, and 5G ISAC capabilities. The solution supports real-time detection and tracking, unified situational awareness, depth estimation, and adaptive monitoring in complex environments. 
Level 4: Accessing time-domain samples from RUs 
The fourth level is intended to give developers access to raw time-domain IQ samples at the RU, close to the antenna. These samples preserve signal details that communications processing may reduce or remove, giving sensor algorithms more information to analyze. Software and tools for RU-level sensing are planned for release in 2027. 
WNC unveiled a massive multiple-input multiple-output (MIMO) O-RAN radio unit (O-RU) with 32 transmit and 32 receive channels (32T32R), planned for integration with the NVIDIA Aerial Testbed . Access to measurements across the antenna array can support research into finer spatial discrimination for object localization and tracking, extending the capabilities developers can explore beyond 4T4R configurations with four transmit and four receive channels. 
Time-domain signals can help developers study subtle motion through micro-Doppler—the small frequency variations caused by moving parts, such as drone rotors. Preserving these details can help developers investigate object classification alongside detection and tracking. Combined with spatial measurements from the antenna array, this access broadens the sensing techniques developers can evaluate with Aerial Sense. 
Developing sensing algorithms with data and digital twins 
Collecting and labeling data for sensing algorithms can be costly. Aerial Sense provides measured datasets and tools for generating synthetic data. 
Two ISAC datasets captured with the dApp framework are available on Hugging Face: indoor PUSCH channel estimates and outdoor SRS IQ samples with video. Developers can replay these measurements with E3 Agent Standalone to evaluate dApps before live testing. With NVIDIA Aerial ISAC SDK 1.1, the SRS dataset includes outdoor multi-UE runs with pedestrians, a car, and a robot. 
Simulation complements measured data by helping developers evaluate sensing algorithms in scenarios that are difficult to reproduce. 
NVIDIA Aerial Omniverse Digital Twin (AODT) runs in real time with the full DU and UE workload, so developers can test sensing algorithms using the software stack intended for deployment. Together with Sionna RT simulation notebooks in the NVIDIA Aerial ISAC SDK, it supports evaluation before hardware is available using measured and synthetic data. 
Get started 
Developers can begin exploring DU-level sensing with the NVIDIA Aerial ISAC SDK , E3 Agent Standalone , and recorded datasets . Replay compatible measurements, evaluate a sensing dApp against a documented example, and measure latency and sensing quality before testing on a live RAN. 
For updates on UE, multimodal, and RU sensing tools, join the NVIDIA 6G Developer Program . 

Discuss (0) 

Tags 

Developer Tools & Techniques | Networking / Communications | Simulation / Modeling / Design | Telecommunications | Aerial | CUDA | Holoscan | Omniverse | Intermediate Technical | Deep dive | 5G / 6G | GTC DC 

About the Authors 

About Cindy Goh 
Cindy leads Product Marketing for AI-RAN and 6G at NVIDIA, driving the strategy for the next generation of intelligent wireless networks. With a deep foundation in semiconductor innovation, she previously led Technical Marketing and IP Product Management at Intel and Altera. Cindy holds both an M.S. and B.S. in Electrical Engineering from the University of Southern California. View all posts by Cindy Goh 

About CC Chong 
CC Chong is the senior director and head of Aerial product management at NVIDIA. Before joining NVIDIA, she was most recently senior director and GM of wireless and access business unit in the Intel Programmable Solutions Group. Chong received her Ph.D., in electronics and electrical engineering from the University of Edinburgh in Scotland and her bachelor's in electronics and electrical engineering from the University of Manchester. She was a recipient of the Ten Outstanding Young Malaysian Awards under the category “Scientific and Technological Development” in 2006. View all posts by CC Chong 

About Chris Dick 
Chris Dick joined NVIDIA in 2020, where he's a wireless architect working on applying AI and machine learning to 5G and 6G wireless. From 1998 to 2020, he was a fellow and the DSP chief architect at Xilinx. Chris has worked on research and product development in the areas of 3G, 4G, 5G, Docsis 3.1 cable access networks, and digital front-end technology for cellular systems, long-instruction word processor architectures, and compilers for signal processing and machine learning. Before moving to Silicon Valley in 1998, he was a tenured academic in Melbourne, Australia for 13 years. He has over 200 publications and 90 patents, and was an adjunct professor at Santa Clara University, where he has taught courses on real-time signal processing and machine learning for 18 years. In 2018, he was awarded the IEEE Communications Society award for Advances in Communication for research in full-duplex wireless communication. View all posts by Chris Dick 

About Davide Villa 
Davide Villa is a senior software engineer on the NVIDIA Aerial Wireless team. Before joining NVIDIA, he was a research scientist at United Technologies Research Center (now RTX) in Cork, Ireland, and interned at Samsung Research America and NVIDIA. He holds a Ph.D. in computer engineering from Northeastern University in Boston, and B.S. and M.S. degrees from the University of Pisa and the Sant’Anna School of Advanced Studies in Italy. His research interests include 5G and beyond cellular networks, Open RAN, integrated sensing and communications, and software-defined networking for experimental wireless testbeds. View all posts by Davide Villa 

About Russell Ford 
Russell Ford is a senior technical marketing engineer at NVIDIA, where he contributes to proof-of-concept development and enables partner solutions for 6G AI-RAN. He has nearly a decade of industry experience working in wireless networks and AI. Russell holds a Ph.D. in computer science, as well as an M.S. and B.S. in electrical engineering. He holds over 20 granted patents and has authored over 20 conference and journal papers. View all posts by Russell Ford 

About Mauro Belgiovine 
Mauro Belgiovine joined NVIDIA full-time in 2025 to continue his research on deep learning applications to wireless communication, digital twins, semantic communications, and generative AI. He received his B.S. and M.S. in computer science from the University of Bologna, Italy, in 2013 and 2017, respectively. He received his Ph.D. in computer engineering from Northeastern University in Boston in 2025 under the guidance of Professor Kaushik Chowdhury. View all posts by Mauro Belgiovine 

Comments