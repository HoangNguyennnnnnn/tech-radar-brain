---
type: rss-capture
created: 2026-07-24
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/a-practical-guide-to-gpu-initiated-communication-for-molecular-dynamics-at-scale/
published: "2026-07-23T18:54:20Z"
---

# A Practical Guide to GPU-Initiated Communication for Molecular Dynamics at Scale

> Nguồn: https://developer.nvidia.com/blog/a-practical-guide-to-gpu-initiated-communication-for-molecular-dynamics-at-scale/ · 📅 2026-07-23T18:54:20Z

Simulation / Modeling / Design 
 
 
 A Practical Guide to GPU-Initiated Communication for Molecular Dynamics at Scale 
 Jul 09, 2026 
 By Mahesh Doijade , Andrey Alekseenko , Ania Brown , Alan Gray , Jan Ciesko and Szilárd Páll 
 
 
 
 Discuss (0) 
 
 
 
 
 
 L 
 T 
 F 
 R 
 E 
 
 AI-Generated Summary 
 
 Like 
 
 Dislike 
 
 
 
 
 Traditional MPI-based halo exchange in GROMACS incurred significant scalability bottlenecks due to CPU-orchestrated communication, with up to 12 blocking CPU-GPU synchronizations per timestep in 3D decompositions, severely limiting iteration rates on modern heterogeneous clusters. 
 Introducing GPU-initiated remote memory access with NVIDIA NVSHMEM eliminated the CPU from the communication critical path, enabling device-side packing, transfer, and signaling within a fused kernel, which permitted maximal overlap of communication and computation. 
 The optimized design leveraged dependency-aware kernel fusion, partitioning each pulse's atom index map into independent and dependent subsets, allowing immediate packing and transfer of most data and fine-grained per-pulse signaling for the dependency tail; this reduced kernel launches per timestep from six to one. 
 Interconnect-aware transport logic routed direct stores via NVLink using nvshmem_ptr and system-scope release stores for GPU-GPU transfers, while defaulting to NVSHMEM put operations over RDMA fabrics (such as InfiniBand) for non-NVLink peers; the approach also exploited NVIDIA Hopper's TMA engine for efficient bulk remote stores. 
 Benchmarking on the NVIDIA Eos supercomputer and NVIDIA GB200 NVL72 clusters demonstrated up to 2x improved intra- and inter-node strong scaling performance versus GPU-aware MPI, particularly for latency-bound systems; the approach generalizes to any HPC application with halo exchange patterns, though standardization of GPU-native communication primitives remains an open challenge. 
 AI-generated content may summarize information incompletely. Verify important information. Learn more 
 
 
 
 Molecular dynamics (MD) simulations are among the most demanding workloads in computational science. Using them, researchers can observe atomic behavior in extraordinary detail, from protein folding to drug and materials discovery. 
 But they come at a steep cost. Simulations model hundreds of thousands to tens of millions of atoms, advancing femtoseconds per step across billions of steps. Because problem size is typically fixed, parallelization must spread work across all available resources simultaneously, a regime known as strong scaling. 
 GROMACS is one of the world’s most widely used MD packages. Modern hardware and heterogeneous CPU-GPU parallelization has pushed performance into the sub-millisecond regime, reaching 100–200 microseconds per time-step across multiple GPUs. Achieving strong scaling at this level demands extremely low kernel latency, but GPU-to-GPU communication remains a fundamental bottleneck as simulations scale across more GPUs. 
 Most large-scale HPC applications, including GROMACS, use the Message Passing Interface (MPI) for inter-process communication. However, MPI was designed for CPU-centric execution. 
 When GROMACS runs on GPUs, the communication workflow forces the GPU to pause while the CPU orchestrates data transfers before signaling the GPU to resume. In GROMACS’s halo exchange—the algorithm that shares boundary atom data between neighboring GPU domains—this handoff repeats across all three spatial dimensions, consuming more than 50% of total CPU wall time at peak iteration rates and capping scalability. 
 In this post, we examine strategies to eliminate this bottleneck by replacing CPU-orchestrated MPI with GPU-native communication using NVSHMEM . 
 Accelerating GROMACS using Device-initiated Remote Memory Access 
 The key to accelerating GROMACS is eliminating CPU-GPU handoffs with GPU-native communication. NVIDIA NVSHMEM is a library for implementing remote memory access based on the OpenSHMEM partitioned global address space model. NVSHMEM enables GPU kernels to initiate data transfers directly, removing the CPU from the critical path and enabling better overlap of computation and communication. 
 The GROMACS halo exchange uses a staged forwarding mechanism: data is relayed through intermediate ranks within each spatial dimension across one or more communication steps, or pulses. Each pulse begins with a pack kernel that gathers boundary atoms into a contiguous send buffer. This creates a chain of dependencies between communication phases (Z → Y → X) that the traditional implementation handles through coarse phase-level serialization. The reformulation replaces these coarse barriers with fine-grained per-pulse signals expressed directly in a fused kernel. 
 A natural starting point is the stream-triggered API (nvshmemx_put_signal_nbi_on_stream), which removes CPU-GPU synchronization barriers with minimal code restructuring. It has two limitations: communication can only begin at a kernel boundary, preventing pack/communication overlap within a pulse, and stream-governed sequencing means the dependent forwarding chain (Z → Y → X) cannot be fused. 
 We address both with fine-grained per-pulse dependencies in the Replacing host-side communication and Enabling parallelism across pulses sections. 
 Figure 1. GROMACS GPU-resident MPI schedule for 2D DD with two X/F communication pulses. CPU timeline (top) shows kernel launches, GPU sync waits, and MPI. GPU streams (bottom) show overlapping work and force communication 
 The following figure shows execution diagrams of a simulation timestep with two communication pulses, showing how kernel-initiated RMA, kernel fusion, and event-driven multi-queue execution overlap communication and computation. 
 
 Figure 2. GROMACS NVSHMEM schedule for 2D DD. Overlapping CPU kernel launches and GPU compute streams remove halo exchange from the critical path 
 From MPI baseline to optimized GPU-native halo exchange 
 The existing MPI-based halo exchange relays data through neighboring ranks to minimize communication volume, but at the cost of sequential dependencies across the three phases (Z → Y → X), each containing one or more pulses. The following code shows the coordinate halo-exchange pack kernel and its host-side invocation from the GROMACS source code. 
 ```cuda
// GPU kernel: pack boundary atom coordinates into a contiguous send buffer 
__global__ void packSendBufKernel(float3* dataPacked, // packed coordinate buffer 
 const float3* data, // full coordinate array 
 const int* map, // index map: which atoms to pack 
 const int mapSize) 
{ 
 int threadIndex = blockIdx.x * blockDim.x + threadIdx.x; 
 if (threadIndex < mapSize) 
 { 
 dataPacked[threadIndex] = data[map[threadIndex]]; 
 } 
}

// GPU kernel: unpack received halo forces, scatter back into the force array via index map 
template<bool accumulate> 
__global__ void unpackRecvBufKernel(float3* forces, // full force array 
 const float3* dataPacked, // received packed forces 
 const int* map, 
 const int mapSize) 
{ 
 int threadIndex = blockIdx.x * blockDim.x + threadIdx.x; 
 if (threadIndex < mapSize) 
 { 
 if (accumulate) 
 forces[map[threadIndex]] += dataPacked[threadIndex]; 
 else 
 forces[map[threadIndex]] = dataPacked[threadIndex]; 
 } 
} 
```

```c
// CPU host code: coordinate halo exchange (MPI path)
for each dimension d in [Z, Y, X]:
 for each pulse p in dimension d:
 // 1. Launch GPU pack kernel on non-local stream
 packSendBufKernel<<<grid, block, 0, nonLocalStream>>>(
 sendBuf, coords, indexMap, mapSize);

 // 2. CPU blocks until GPU pack completes
 cudaStreamSynchronize(nonLocalStream); // *** BLOCKING ***

 // 3. CPU orchestrates MPI transfer
 MPI_Isend(sendBuf, sendSize, sendRank, ...);
 MPI_Irecv(coords + atomOffset, recvSize, recvRank, ...);
 MPI_Waitall(...); // *** BLOCKING ***

 // Received data lands directly
 // in the coordinate buffer at the correct offset and is consumed
 // by the non-local non-bonded force kernel as-is.
``` 
 While these kernels are simple, the bottleneck is the CPU-side control flow that wraps them. Every pulse requires the CPU to block on the GPU, start an MPI transfer, and signal the GPU to resume a serializing sequence for each pulse across all three dimensions. 
 The force halo exchange follows the same pattern but in the reverse direction (X → Y → Z). The rank that sent coordinates now receives the forces computed on those halo atoms, and forces require a scatter-unpack step through unpackRecvBufKernel because they must accumulate into the correct positions in the full-force array. 
 Every pulse requires two blocking CPU–GPU synchronizations: one before the MPI invocation to guarantee the pack kernel has completed, and one enforced before the next pulse can consume forwarded data. With a 3D decomposition and one pulse per dimension, that is six blocking waits per time-step for coordinates and six more for forces—12 in total. Each adds latency to the critical path, impacting GROMACS iteration rates. 
 Replacing host-side communication with NVSHMEM 
 Building on this idea, the first design folds packing, the remote put, and the completion-wait into a single kernel per communication pulse. The host still issues launches in pulse order, but it drops the CPU–GPU barriers that sat between pulses. Correct execution order is now guaranteed by the NVIDIA CUDA stream alone. The host invocation of the fused pack-put-wait kernel and its implementation are: 
 ```c
// CPU host code: one kernel launch per pulse, no CPU-GPU sync in between
int pulseOffset = 0;
for each dimension d in [Z, Y, X]:
 for each pulse p in dimension d:
 // Pack + send + wait are fused into a single GPU kernel
 packSendBufAndPutNvshmemKernel<<<grid, block, 0, nonLocalStream>>>(
 coords, dataPacked, indexMap, sendSize,
 sendRank, atomOffsetInSendRank,
 signalReceiverRank + pulseOffset, signalCounter, bar, recvSize);
 pulseOffset++;
``` 
 The entire pack–put–wait operation is fused into a single device-side launch. Adapted from the GROMACS implementation, the kernel is: 
 ```cuda
__global__ void packSendBufAndPutNvshmemKernel(
 float3* coords, float3* dataPacked, int* map,
 int sendSize, int sendRank, int atomOffsetInSendRank,
 uint64_t* signalReceiverRank, uint64_t signalCounter,
 cuda::barrier<cuda::thread_scope_device>* bar, int recvSize)
{
 int tid = blockIdx.x * blockDim.x + threadIdx.x;

 if (sendSize > 0)
 {
 // Pack: grid-stride gather into contiguous send buffer
 for (int i = tid; i < sendSize; i += blockDim.x * gridDim.x)
 dataPacked[i] = coords[map[i]];

 // Device-scoped barrier: all CTAs must finish packing before put
 auto token = bar->arrive();

 if (blockIdx.x == 0)
 {
 bar->wait(std::move(token));

 // Put packed data into peer's coordinate array
 nvshmemx_float_put_signal_nbi_block(
 &coords[atomOffsetInSendRank], // peer destination
 dataPacked, // local source
 sendSize * 3, // float count
 signalReceiverRank, signalCounter,
 NVSHMEM_SIGNAL_SET, sendRank);
 }
 }

 // Wait for incoming data from recvRank before exiting
 if (tid == 0 && recvSize > 0)
 nvshmem_signal_wait_until(signalReceiverRank, NVSHMEM_CMP_EQ, signalCounter);
}
``` 
 This implementation eliminates all CPU-GPU synchronization from the critical path. The CPU only performs kernel launches, which can overlap with GPU execution. All GPU threads (CTAs) arrive at a device-scoped barrier after packing, and block 0 waits on that barrier to ensure all threads have finished before issuing the nvshmemx_float_put_signal_nbi_block call. That call transfers the packed data to the peer and sets signalReceiverRank on the peer to confirm completion; the receiver waits on that signal before consuming the data. 
 However, note that this version still processes pulses sequentially (stream ordering enforces it), and each pulse still incurs a separate kernel launch. 
 Optimizing for efficient transfers across NVIDIA NVLink-connected GPUs 
 In the design described, data always routes through the NVSHMEM transport ( nvshmemx_float_put_signal_nbi_block ), which works for any interconnect, but when the peer is NVLink-connected, GPUs can load/store directly into each other’s memory. Instead of packing into a local buffer and issuing a put, pack directly into the peer’s coordinate array and eliminate the separate global memory round-trip. 
 nvshmem_ptr(remotePtr, peerRank) returns a non-null device pointer when the peer is reachable via NVLink, and null otherwise. We query this once in the kernel and branch accordingly, as shown: 
 ```cuda
__global__ void packSendBufAndPutNvshmemKernel(
 float3* coords, float3* dataPacked, int* map,
 int sendSize, int sendRank, int atomOffsetInSendRank,
 uint64_t* signalReceiverRank, uint64_t signalCounter,
 cuda::barrier<cuda::thread_scope_device>* bar, int recvSize)
{
 int tid = blockIdx.x * blockDim.x + threadIdx.x;

 if (sendSize > 0)
 {
 // Probe for NVLink: non-null means direct store is possible
 float3* remotePtr = (float3*)nvshmem_ptr(coords, sendRank);
 bool isNVLink = (remotePtr != nullptr);

 // NVLink: pack directly into peer's coordinate buffer
 // IB: pack into local staging buffer for later put
 float3* dest = isNVLink ? (remotePtr + atomOffsetInSendRank)
 : dataPacked;

 for (int i = tid; i < sendSize; i += blockDim.x * gridDim.x)
 dest[i] = coords[map[i]];

 auto token = bar->arrive();

 if (blockIdx.x == 0)
 {
 bar->wait(std::move(token));

 if (isNVLink)
 {
 // Data already in peer memory — just signal completion
 uint64_t* peerSignal = (uint64_t*)nvshmem_ptr(
 signalReceiverRank, sendRank);
 storeReleaseSysAsm(peerSignal, signalCounter);
 }
 else
 {
 // IB: combined data transfer + signal notification
 nvshmemx_float_put_signal_nbi_block(
 (float*)&coords[atomOffsetInSendRank],
 (float*)dataPacked,
 sendSize * 3,
 signalReceiverRank, signalCounter,
 NVSHMEM_SIGNAL_SET, sendRank);
 }
 }
 }

 if (tid == 0 && recvSize > 0)
 nvshmem_signal_wait_until(signalReceiverRank, NVSHMEM_CMP_EQ, signalCounter);
}
``` 
 On the NVLink path, the packing loop writes directly into the exact location in the peer’s coordinate array. Once block 0 confirms all CTAs have finished packing using the device-scoped barrier, it signals the peer with a system-scope release store ( st.release.sys ), which ensures all the preceding direct writes are visible to the peer before it reads the signal. No additional data put operation is needed because the data is already in place. 
 When nvshmem_ptr returns null, the behavior matches the first design. Data is packed into a local staging buffer and handed off to nvshmemx_float_put_signal_nbi_block , which the NVSHMEM transport delivers over InfiniBand, Slingshot, or other RDMA fabrics. 
 This optimization highlights an important asymmetry between the two paths. The NVLink path requires many CUDA cores (SMs) issuing stores concurrently to saturate the NVLink bandwidth, whereas the InfiniBand path only needs a single thread (CTA) to initiate a bulk transf
