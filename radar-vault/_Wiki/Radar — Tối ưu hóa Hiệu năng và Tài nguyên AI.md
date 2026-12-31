---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- vLLM
- KV Cache
- GPU Kernel
- CoPack-Agents
- NumericBridge
updated: '2026-12-31'
status: draft
source_count: 7
---

# Tối ưu hóa Hiệu năng và Tài nguyên AI

> 📄 Thông tin · 7 nguồn · 🗓 🆕 Mới 2026-12-26

## Điểm chính

- CoPack-Agents tối ưu hóa việc chạy hàng trăm tác nhân trên một máy chủ bằng cách quản lý bộ nhớ không dùng swap và lập lịch KV cache thông minh.
- Hệ thống Assay cho phép tác nhân AI tự viết và tối ưu hóa GPU kernel, giúp tăng thông lượng phục vụ mô hình.
- Công nghệ nén KV cache xuống 2KB/token giúp tăng gấp 21-32 lần số lượng batch đồng thời cho các mô hình long-context.
- NumericBridge hỗ trợ chẩn đoán và sửa lỗi sai lệch số học (numerical discrepancies) khi chuyển đổi mô hình giữa GPU và NPU.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Tối ưu hóa Hiệu năng và Tài nguyên AI (chi tiết)|Tối ưu hóa Hiệu năng và Tài nguyên AI — chi tiết]]

## Nguồn (7)
- [[2026-12-26_radar_CoPack-Agents_Zero-Swap_Memory|CoPack-Agents: Zero-Swap Memory Reclamation and Phase-Aware KV Scheduling for Co-Located AI Agents]] · [link](https://arxiv.org/abs/2612.35695) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_AgentCore_RL_Toolkit_Scalable_|AgentCore RL Toolkit: Scalable and Portable Reinforcement Learning for Long-Horizon LLM Agents]] · [link](https://arxiv.org/abs/2612.31645) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Assay_Agents_Propose_Code_Disp|Assay: Agents Propose, Code Disposes Large Gate-Guarded Autonomous Optimization of LLM Inference Throughput]] · [link](https://arxiv.org/abs/2612.31832) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_The_Price_of_Control_An_Empiri|The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization]] · [link](https://arxiv.org/abs/2612.39995) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_NumericBridge_Mitigating_Numer|NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale]] · [link](https://arxiv.org/abs/2612.41334) · 📅 Fri, 25 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_MoE-Suika_Reusing_Quantized_Dr|MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading]] · [link](https://arxiv.org/abs/2612.32217) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-26_radar_The_2KB_Token_Attending_Direct|The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache]] · [link](https://arxiv.org/abs/2612.40502) · 📅 2026-12-25T00:00:00.000Z

## Liên quan
- [[Radar — Tối ưu hóa hiệu năng và Hạ tầng AI]]
- [[Radar — Hạ tầng tối ưu bộ nhớ và quản trị cho hệ thống LLM]]
- [[Radar — Tối ưu hóa suy luận và kiến trúc mô hình]]
- [[Radar — Tối ưu hóa hiệu năng và Nén mô hình]]
- [[Radar — Nén bộ nhớ KV-Cache tự động cho mô hình ngôn ngữ lớn]]