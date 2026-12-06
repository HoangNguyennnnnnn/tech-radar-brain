---
confidence: low
created: 2026-08-21
published: '2026-08-20T18:15:36Z'
source: https://developer.nvidia.com/blog/advancing-semiconductor-innovation-across-materials-engineering-and-manufacturing/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Advancing Semiconductor Innovation Across Materials Engineering and Manufacturing

> Nguồn: https://developer.nvidia.com/blog/advancing-semiconductor-innovation-across-materials-engineering-and-manufacturing/ · 📅 2026-08-20T18:15:36Z

Simulation / Modeling / Design 

Advancing Semiconductor Innovation Across Materials Engineering and Manufacturing 
Applied Materials and NVIDIA collaborate on an end-to-end digital development model 
Jul 26, 2026 
By Azi Riahi , Pawini Mahajan , Umesh Kelkar and Kyla Zhao 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
Applied Materials and NVIDIA have built an end-to-end digital development model that connects atomic-scale materials discovery, process engineering, and factory optimization into a continuous semiconductor innovation pipeline. 
The Ginestra simulation platform integrates NVIDIA cuDSS to accelerate sparse linear algebra, delivering up to a 10x speedup that lets engineers run thousands of virtual experiments across material combinations and reaction pathways. 
NVIDIA cuEST accelerates density functional theory workflows, reducing simulations that took five days on 64 CPU cores to about two hours on a single NVIDIA B200 GPU — an approximately 55x speedup. 
The Applied Materials ACE+ platform uses NVIDIA PhysicsNeMo to convert multiphysics simulation results into real-time digital twins, running topography simulations up to 35x faster and enabling interactive parameter exploration. 
NVIDIA Omniverse libraries power physically accurate fab digital twins that optimize layouts, simulate material flow, identify bottlenecks, and validate operational strategies before deployment. 
Next Steps 
Explore accelerating semiconductor design and manufacturing to learn how NVIDIA technologies apply across the innovation lifecycle. 
Review cuEST for high-accuracy electronic-structure modeling on GPUs. 
Review cuDSS for accelerated large-scale engineering simulations. 
Review NVIDIA PhysicsNeMo for transforming simulation data into real-time digital twins. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

As AI workloads increase, explosive compute demand is pushing the semiconductor industry to meet unprecedented performance targets. Even small delays can have outsized financial impact in fast-moving AI hardware cycles. Simultaneously, the shift from chip-level optimization to system-level engineering is compounding thermal and power challenges. 
Meeting these demands requires breakthroughs in materials deep within the device stack. This calls for advanced modeling and simulation beyond what conventional approaches can deliver. 
This post explores how Applied Materials and NVIDIA are tackling this challenge with an end-to-end digital development model that combines Applied Materials leadership in materials engineering and semiconductor manufacturing with NVIDIA CUDA-X libraries . This collaboration accelerates the entire innovation pipeline—from atomic-scale discovery and engineering through process development to factory optimization. 
How are NVIDIA and Applied Materials accelerating semiconductor innovation? 
At the front end, GPU-accelerated simulations expand the design space, giving materials engineers a powerful advantage in developing next-generation devices. In the middle, physics-based modeling speeds up chamber and recipe development. At the back end, AI-driven digital twins predict fab performance before changes hit the production floor. Putting these together creates a continuous flow of insights that drives faster progress from atoms to fabs. 
Figure 1. The end-to-end digital model developed by NVIDIA and Applied Materials connects atomic-scale discovery, process engineering, and factory optimization. Image credit: Applied Materials 
Advancing atomic-scale materials modeling 
As geometric scaling slows, progress in advanced semiconductors increasingly hinges on materials innovation in dielectrics, conductors, and other thin films. At atomic levels, even minor variations in material structure and interfaces can significantly impact performance, reliability, and yield. Identifying these effects through physical experimentation alone is too slow and costly. 
Applied Materials addresses this constraint with Ginestra, a physics-based, defect-centric simulation platform that connects material properties and defects to predicted device performance. One key application is the high-k metal gate (HKMG) stacks in gate-all-around (GAA) transistors and other advanced 3D devices, which pack five distinct materials into a space barely 1/10,000th the width of a human hair. By combining metrology data with first-principles simulation, Ginestra projects device variability and reliability directly from atomic-scale material characteristics. 
Figure 2. Gate-all-around transistor and gate stack layer breakdown . Image credit: Applied Materials 
Historically, achieving the required simulation fidelity needed significant compute time, restricting how broadly engineers could explore the materials landscape. By integrating NVIDIA cuDSS (CUDA-X Direct Sparse Solver) into Ginestra, Applied Materials accelerates the sparse linear algebra at the core of these simulations, delivering up to a 10x speedup over CPU-only approaches without sacrificing accuracy. Engineers can now run thousands of virtual experiments across material combinations and reaction pathways, dramatically expanding the pool of viable candidates. 
While this broadens the search space, accurate atomic-level prediction also depends on density functional theory (DFT), the industry-standard method for modeling electronic structure. DFT is highly predictive but also highly compute-intensive. Traditional CPU-based simulations can take days or even weeks, limiting DFT industrial scalability. 
NVIDIA cuEST (CUDA Electronic Structure Theory) accelerates the most demanding steps of the DFT workflow. cuEST is one of the most recent CUDA-X libraries offered by NVIDIA to accelerate quantum chemistry applications on GPUs. Its modular APIs accelerate the most computationally demanding building blocks of Gaussian-basis density functional theory while integrating with existing quantum chemistry workflows. 
On NVIDIA B200 systems, simulations that once took five days on 64 CPU cores can now be completed in about two hours on a single GPU—an approximately 55x speedup. Even complex reaction-search tasks that previously required hundreds of CPU cores for over a week can now run in hours. 
Together, Ginestra workflows and CUDA-X shift more materials engineering into simulation. This helps engineers expand exploration, reduce reliance on costly experiments, and accelerate discovery of optimal materials. 
Bringing materials innovation to high-volume manufacturing 
After identifying promising materials, the next challenge is translating those insights into repeatable, high-yield manufacturing processes governed by tightly coupled physics—fluid flow, heat transfer, plasma dynamics, surface reactions, and electromagnetic effects. 
Figure 3. Applied Materials ACE+ platform simulates coupled chamber physics—fluid flow, heat transfer, plasma dynamics, and surface reactions—running up to 35x faster with NVIDIA PhysicsNeMo. Image credit: Applied Materials 
The Applied Materials ACE+ platform brings these multiphysics models together to simulate how chamber design, hardware configuration, and process parameters interact. NVIDIA PhysicsNeMo then converts simulation results into real-time digital twins of process behavior. 
With GPU acceleration, ACE+ topography simulations run up to 35x faster—compressing workflows that once took days into same-day results. Engineers can dynamically explore parameter changes and see instant impact, shifting from batch-based iteration to a continuous, interactive workflow that converges on optimized conditions much earlier. 
Validated process innovations are then deployed into production using Applied Materials Integrated Materials Solutions platforms. One example is Endura, the semiconductor industry’s most successful metallization system, combining multiple process steps under vacuum to deliver the precision required for advanced chipmaking. From there, the focus expands to the full fab environment, where tool interactions and workflow dynamics ultimately determine throughput, cost, and yield. 
Figure 4. A photorealistic fab digital twin built with NVIDIA Omniverse, used to simulate material flow, spot bottlenecks, and validate operational strategies before deployment. Image credit: Applied Materials 
At the factory scale, Applied Materials leverages NVIDIA Omniverse libraries to build physically accurate digital twins of entire fabs. These environments allow teams to optimize layouts, simulate and streamline material flow, identify bottlenecks, and validate operational strategies before deployment—accelerating ramp to high-volume manufacturing. 
Figure 5. The Applied Materials–NVIDIA digital thread unifies atomic-scale discovery, process engineering, and high-volume manufacturing into one continuous semiconductor innovation pipeline. Image credit: Applied Materials 
Learn more 
To meet the growing compute demands of the AI era, the semiconductor industry must embrace a connected model spanning atomic-scale materials engineering, process development, and manufacturing optimization. By combining Applied Materials’ semiconductor fabrication expertise with NVIDIA CUDA-X accelerated simulation, engineers can tackle critical bottlenecks faster and speed up the path to next-generation technologies. 
More broadly, this reflects the industry’s shift toward cross-ecosystem innovation—exemplified by initiatives like Applied’s EPIC platform—where progress increasingly comes from closer collaboration across the semiconductor value chain. 
cuEST advances high-accuracy electronic-structure modeling, cuDSS accelerates large-scale engineering simulations, NVIDIA PhysicsNeMo transforms simulation data into real-time digital twins, and NVIDIA Omniverse connects data, models, and workflows through physically based digital twins. 
Together, these technologies create a continuous digital thread across the semiconductor innovation lifecycle—accelerating the development of the foundational technologies that will power the future of AI. 
Learn more about accelerating semiconductor design and manufacturing . 

Discuss (0) 

Tags 

Data Center / Cloud | Simulation / Modeling / Design | Hardware / Semiconductor | Omniverse | PhysicsNeMo | Intermediate Technical | News | Computational Chemistry / Materials Science | CUDA-X | featured | Industrial Digitalization / Digital Twin 

About the Authors 

About Azi Riahi 
Azi Riahi is a principal product manager for NVIDIA math libraries. Prior to joining NVIDIA, Azi served as lead product manager for the TPU compiler stack at Google, where she supported the launch of multiple TPU platforms and led key initiatives to improve efficiency and usability within the XLA TPU compiler. Azi holds a Ph.D. in computational mechanics from the University of Toronto and has contributed her expertise as a reviewer and consultant for the U.S. Department of Energy and several national laboratories. View all posts by Azi Riahi 

About Pawini Mahajan 
Pawini Mahajan is a senior product marketing manager for Semiconductor and EDA at NVIDIA, where she drives go-to-market strategy at the intersection of AI, accelerated computing, and chip design. She works closely with ecosystem partners to enable GPU-accelerated EDA and advance next-generation silicon development. Previously, Pawini was a product manager at Synopsys and an Engineering Manager at Intel, where she built deep expertise across the semiconductor lifecycle. She holds a master's degree in Electrical Engineering from Arizona State University and is passionate about mentoring the next generation of engineers. View all posts by Pawini Mahajan 

About Umesh Kelkar 
Dr. Umesh Kelkar leads the Computational Products and Solutions team at Applied Materials, which enables Applied Materials’ product development through multi-physics and multi-scale computational modeling and simulation. He is also responsible for AI & Digital Twin strategy for Applied's Semiconductor Products Group. Umesh joined Applied in 1997 as a process engineer after receiving a master’s degree and PhD in Mechanical Engineering from the University of Arkansas, Fayetteville. View all posts by Umesh Kelkar 

About Kyla Zhao 
Kyla Zhao is a product marketing manager in the Semiconductor Products Group at Applied Materials. She develops strategic messaging and thought leadership that highlight how advances in materials engineering, process innovation, and semiconductor equipment enable the next generation of technology. Kyla holds both a master's degree and a bachelor's degree from Stanford University. View all posts by Kyla Zhao 

Comments 

Comments are closed.