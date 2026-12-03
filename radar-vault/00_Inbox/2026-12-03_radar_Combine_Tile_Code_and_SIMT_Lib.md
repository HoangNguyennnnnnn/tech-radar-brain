---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://developer.nvidia.com/blog/combine-tile-code-and-simt-library-calls-in-one-kernel-with-nvidia-cuda-tile/
published: "2026-12-03T18:56:16Z"
---

# Combine Tile Code and SIMT Library Calls in One Kernel with NVIDIA CUDA Tile

> Nguồn: https://developer.nvidia.com/blog/combine-tile-code-and-simt-library-calls-in-one-kernel-with-nvidia-cuda-tile/ · 📅 2026-12-03T18:56:16Z

NVIDIA CUDA Tile enables you to write GPU kernels in terms of tiles instead of threads. You load a tile of data, operate on it as a whole, and store the result.... NVIDIA CUDA Tile enables you to write GPU kernels in terms of tiles instead of threads. You load a tile of data, operate on it as a whole, and store the result. The compiler maps those operations to threads and manages shared memory and Tensor Cores. Before CUDA 13.5, tile kernels could not call SIMT (single instruction, multiple threads) library device functions directly. 
 Source
