---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.50180
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# AQSpike: Efficient FPGA Hardware Generation for Spiking Neural Networks

> Nguồn: https://arxiv.org/abs/2612.50180 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.50180v1 Announce Type: cross 
Abstract: Spiking neural networks (SNNs) are attractive for efficient and low-latency inference on FPGAs, but their recurrent dynamics pose challenges for both numerical optimization and hardware implementation. Quantization errors can alter neuron-state evolution and spike timing, while temporal mapping requires balancing latency, throughput, and resource utilization. This work presents AQSpike, an open-source training-to-FPGA framework that connects learned heterogeneous precision to bit-exact, structure-aware RTL generation. AQSpike learns fine-grained fixed-point representations for synaptic weights and neuron states within recurrent state transitions. The compiler supports fully unrolled and time-multiplexed synchronous dataflow, specializing constant arithmetic through distributed arithmetic, sparsity-aware LUT6 packing, and target-aware ternary-adder fusion. Time-multiplexed multiply-accumulate (MAC) implementations further support different throughput requirements. Across five benchmarks, complete-test-set RTL simulation confirms bit-exact agreement with the quantized software models. On MNIST, AudioMNIST, and SHD, DSP-free designs achieve 0.17-2 $\mu$s latency, with arithmetic optimizations reducing LUT utilization by approximately 10-20\% in the spiking multilayer perceptron ablations, and achieve higher throughput per LUT on all configurations. On ADC2021, AQSpike achieves 62.5 ns latency and 84.7\% mean AUC while using over 80\% fewer LUTs and FFs than the prior SNN implementation. On the hls4ml 150P jet classification benchmark, with spiking attention, AQSpike achieves state-of-the-art 82.5\% accuracy, with implementations spanning initiation intervals from 4 to 6144 cycles using distributed arithmetic and serial MACs.
