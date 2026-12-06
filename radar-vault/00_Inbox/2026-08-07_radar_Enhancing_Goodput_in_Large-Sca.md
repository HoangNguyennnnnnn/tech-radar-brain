---
confidence: low
created: 2026-08-07
published: '2026-08-06T19:09:37Z'
source: https://developer.nvidia.com/blog/enhancing-goodput-in-large-scale-llm-training-with-nonuniform-tensor-parallelism/
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Enhancing Goodput in Large-Scale LLM Training with Nonuniform Tensor Parallelism

> Nguồn: https://developer.nvidia.com/blog/enhancing-goodput-in-large-scale-llm-training-with-nonuniform-tensor-parallelism/ · 📅 2026-08-06T19:09:37Z

Data Center / Cloud 

Enhancing Goodput in Large-Scale LLM Training with Nonuniform Tensor Parallelism 
Jul 06, 2026 
By Farshad Ghodsian , Dheevatsa Mudigere , Daiyaan Arfeen and Ankit More 

Discuss (0) 

L 
T 
F 
R 
E 

AI-Generated Summary 
Nonuniform Tensor Parallelism (NTP) sustains high Goodput by dynamically adjusting tensor parallelism degree when GPUs experience transient interruptions. 
Dynamic power boosting compensates for reduced GPU counts by temporarily elevating clock frequencies, keeping affected data parallel replicas in sync with healthy ones. 
Efficient resharding overlapped with backward computation and parameter synchronization limits overhead to less than 1% for healthy replicas. 
The approach demonstrates hardware-software co-design using advanced rack electrical and thermal headroom to maintain steady throughput during large-scale LLM training. 
Research is extending these concepts to Nonuniform Expert Parallelism (NEP) for Mixture-of-Experts models where standard tensor parallelism is less suitable. 
Next Steps 
Explore the NVIDIA Resiliency Extension (NVRx) for production-ready fault tolerance features. 
Review the Nonuniform Tensor Parallelism Readme to learn about its recent addition to the NVIDIA Megatron Core developer branch. 

Powered by NVIDIA Nemotron. AI-generated content may summarize information incompletely. Verify important information. Learn more 

Training LLMs at massive scale brings unique infrastructure challenges, especially as jobs span thousands of GPUs and run for extended periods. The longer these jobs run, the greater the likelihood of encountering unscheduled interruptions or resource fluctuations. Even infrequent device unavailability can have outsized effects on tightly interconnected clusters, resulting in slowdowns for a given training run. 
For large-scale training jobs, elastically adapting the job to the number of available GPUs is a powerful method to improve Goodput . In the context of AI training, Goodput represents the critical measure of useful, convergence-driving work completed, rather than just raw hardware throughput. 
Effective methods for elastic scaling today include dropping a data replica, utilizing fast checkpoint-restarts, or swapping to hot spares. These methods enable LLM jobs to adapt to GPU availability changes while maintaining balance across the system. However, they also incur some amount of lost throughput and higher cost during the period that the training job is running in a reduced availability condition. 
A recent paper on Nonuniform Tensor Parallelism (NTP) introduces a forward-looking, experimental framework that builds on these methods in a way that minimizes throughput overheads. Combined with potential dynamic power boosting to offset any performance loss, throughput remains steady, transforming interruptions into manageable and recoverable events. 
NTP’s core contribution is its ability to sustain high Goodput by preventing transient device issues from stalling large, interconnected training jobs. By dynamically adjusting the tensor parallelism degree and intelligently overlapping the necessary data resharding, NTP minimizes lost time and computational effort. 
This ensures the cluster spends a maximal amount of its operating time performing useful work, preserving the overall integrity and efficiency of the training run even as hardware conditions fluctuate. 
Challenges with large-scale training 
AI model training is a parallel undertaking, spanning thousands of GPUs. A common technique to parallelize these workloads is tensor parallelism (TP), where the layers of the neural network are split across a tightly-coupled group of GPUs. The number of GPUs in this group coincides with the scale-up domain, which is interconnected with high-speed interconnects like NVIDIA NVLink. On NVIDIA Blackwell and NVIDIA Blackwell Ultra systems, NVLink connects up to 72 GPUs at 1,800 GB/s, supporting all-to-all communication within a single hop. 
Figure 1. Scale-up domain size of NVIDIA Blackwell Ultra HGX B300 NVL8 compared to NVIDIA GB300 NVL72 
In a typical scenario, a frontier LLM is trained across a cluster of racks, each housing multiple servers. A single rack of servers forms the scale-up domain and makes up a single TP group. Data parallelism (DP) then replicates the model across multiple such scale-up domains, each processing a different batch of data. A change in GPU status within a scale-up domain can affect the efficiency of that TP group. Because GPUs in the same TP group share tightly coupled computations, an issue with one device may reduce training performance or require temporary rebalancing to maintain progress. 
As data center architectures evolve to support larger scale-up domains, going from eight to 72 GPUs and beyond, maximizing the productive uptime of every healthy device becomes the key to achieving high Goodput. 
The paper notes that rather than allowing localized, transient interruptions to dictate overall training throughput, systems can be designed to keep the vast majority of active GPUs continuously processing. By adapting to these hardware fluctuations, clusters can maintain the highly efficient resource use required to optimize Goodput during large-model training at scale. 
Training usually involves a pipeline where each stage depends on the timely completion of prior steps. If one GPU experiences delays within a TP group, it can slow synchronization or processing across that group, causing temporary stalls or reduced throughput until the system recovers or redistributes the workload. 
How NTP maintains training 
The fundamental idea behind NTP is to ensure a DP replica remains productive even during transient hardware interruptions. Upon resuming from the latest checkpoint, the model automatically adapts its configuration to the available hardware, maintaining partial functionality to keep the pipeline moving without completely losing that replica’s contribution. 
The following dives deeper into how NTP achieves this resilience. 
Dynamic TP degree adaptation 
When a GPU within a scale-up domain experiences an interruption, the system identifies the affected group and automatically reconfigures its tensor parallelism to utilize only the remaining functional GPUs. For example, if a TP group of eight GPUs experiences one drop-out, it can dynamically switch to a TP degree of seven. That model shard continues its computations, preventing a complete loss of its contribution. The remaining GPUs within the group increase their individual workload, enabling the training job to maintain high Goodput and availability even when a subset of resources is experiencing issues. 
Power boosting for performance compensation 
Reducing the TP degree isn’t enough to maintain global throughput. A DP replica with fewer GPUs will inherently run slower, causing the entire DP system to stall, waiting for the slowest replica. To counteract this, the study proposes a rack design that incorporates improved electrical and thermal capabilities. This design enables power-boosting of the scale-up domains with reduced availability. By dynamically increasing the power supplied to the active GPUs in an affected domain, clock frequencies and computational throughput can be temporarily elevated. 
The DP replica with the reduced TP degree can effectively catch up and keep pace with the other, fully functional replicas, preventing global synchronization bottlenecks and ensuring that the cluster’s Goodput remains highly optimized despite localized hardware fluctuations. 
Efficient resharding 
The dynamic adjustment of the TP degree requires an efficient mechanism for redistributing the model’s tensor shards among the remaining GPUs. NTP employs a clever resharding technique overlapped with other computational stages. 
By performing this resharding during the backward computation and parameter synchronization phases, the overhead introduced to healthy replicas is minimized, often to less than 1%. This careful scheduling maximizes compute efficiency, seamlessly sustaining optimal Goodput without the adaptation mechanism itself becoming a performance bottleneck. 
Figure 2. NTP enables gradient resharding to overlap with backward computation and sync to hide the cost efficiently 
NTP builds a more resilient path to scaled AI training 
This work underscores the critical importance of co-designing hardware and software to address the challenges inherent in large-scale AI training. The integration of NTP with advanced rack designs, which provide the electrical and thermal headroom needed for dynamic power-boosting, serves as a prime example of how thoughtful hardware innovations can profoundly complement sophisticated software solutions. 
This symbiotic relationship between hardware and software is essential for unlocking higher levels of performance, efficiency, steady Goodput and resilience in the next generation of AI systems. As a forward-looking, experimental feature, NTP demonstrates what’s possible when resilience is baked directly into the parallelism strategy. 
Building on this foundation, research is already underway to extend these concepts to Nonuniform Expert Parallelism (NEP), optimizing resilience for Mixture-of-Experts (MoE) models where standard tensor parallelism is less ideal. 
Check out production-ready fault tolerance and resiliency features available in NVIDIA Resiliency Extension (NVRx) or the Nonuniform Tensor Parallelism Readme to learn more about its recent addition to the developer branch of NVIDIA Megatron Core . 

Discuss (0) 

Tags 

Data Center / Cloud | Developer Tools & Techniques | MLOps | General | Blackwell | HGX | Intermediate Technical | Deep dive | featured | LLM Techniques 

About the Authors 

About Farshad Ghodsian 
Farshad Ghodsian is a senior technical marketing engineer at NVIDIA, where he focuses on AI training and inference at scale, performance optimization insights, new model releases, and AI engineering enablement. He brings a wealth of experience at the intersection of AI infrastructure, distributed training, GPU-accelerated computing, and agentic workloads. With this background, he translates cutting-edge research into practical insights for developers, enterprise teams, and business leaders. Prior to NVIDIA, Farshad held technical roles at leading semiconductor and consulting companies, where he helped build and manage large-scale generative AI and MLOps platforms for top technology customers. View all posts by Farshad Ghodsian 

About Dheevatsa Mudigere 
Dheevatsa Mudigere is a senior distinguished engineer in the NVIDIA Compute Architecture group, focusing on the application-driven co-design of large-scale AI systems. He and his team work on understanding current and future AI applications and developing HW/SW technology to enable more capable and efficient AI systems. Before NVIDIA, he worked on designing, building, and deploying production hyperscale AI systems. View all posts by Dheevatsa Mudigere 

About Daiyaan Arfeen 
Daiyaan Arfeen is a deep learning architect at NVIDIA, where he works on scalable AI systems. His work spans areas including fault-tolerant large-model training and resource allocation for LLM inference at DC scale. View all posts by Daiyaan Arfeen 

About Ankit More 
Ankit More is a distinguished engineer and manager in the NVIDIA Compute Architecture group. He leads a team developing hardware and software technologies for resilient, efficient AI systems spanning training, inference, and LLM serving. Before NVIDIA, he focused on accelerated system design for HPC, graph analytics, and AI workloads. He received his Ph.D. in Electrical and Computer Engineering from Drexel University. View all posts by Ankit More 

Comments