---
type: note
aliases:
- GAPMem
- EchoMem
- ESTA-Mem
- E2Mem
- LLM Agent
- Visual Reasoning
source_count: 4
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-27'
---

# Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🆕 Mới 2026-12-05

## Điểm chính

- Khung GAPMem sử dụng ràng buộc biên và đồ thị quan hệ để lọc, truy xuất sở thích người dùng, đạt F1 0,8235 trong truy xuất theo ngữ cảnh.
- Bộ chuẩn EchoMem (1.309 thể thức, ngữ cảnh đến 193K token) chỉ ra các hệ thống lưu trữ được 98,1% bộ nhớ nhưng tỷ lệ phân phối hiệu quả chỉ đạt 52,4%.
- ESTA-Mem tổ chức lịch sử đa agent thành trạng thái nhiệm vụ có cấu trúc, giúp tăng 2,6 và 4,2 điểm phần trăm tương ứng trên benchmark V* và TreeBench.
- E2Mem nén ngữ cảnh 2,7 lần thông qua việc phân chia ranh giới ngữ nghĩa và huấn luyện học máy tăng cường (RL), giúp tăng độ chính xác từ 4,1% đến 47,0% trên [[Radar — Bộ nhớ bền vững cho AI|LongMemEval]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent (chi tiết)|Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent — chi tiết]]

## Nguồn (4)
- [[2026-12-05_radar_GAPMem_Boundary-First_Graph-Co|GAPMem: Boundary-First Graph-Constrained Preference Memory Formation for Personalized LLM Agents]] · [link](https://arxiv.org/abs/2612.05422) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_EchoMem_Evaluating_Implicit_As|EchoMem: Evaluating Implicit Associations in Long-Term Conversational Assistants]] · [link](https://arxiv.org/abs/2612.05380) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_ESTA-Mem_Compiling_Multi-Agent|ESTA-Mem: Compiling Multi-Agent Trajectories into Auditable Memory for High-Resolution Visual Reasoning]] · [link](https://arxiv.org/abs/2612.05939) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_E2Mem_Learning_to_Evolve_Agent|E2Mem: Learning to Evolve Agentic Memory Efficiently via Reasoning within Semantic Boundaries]] · [link](https://arxiv.org/abs/2612.05645) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Evidence-Gated Memory- Bộ nhớ kiểm chứng bằng chứng cho Agent đa thức thể]]