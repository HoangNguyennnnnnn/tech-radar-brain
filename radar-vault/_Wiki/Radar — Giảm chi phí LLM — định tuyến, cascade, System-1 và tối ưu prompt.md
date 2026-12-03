---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["chi phí LLM", "model routing", "cascade", "in-context learning", "DoorDash"]
updated: 2026-12-03
status: draft
source_count: 6
---

# Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- DoorDash giảm 98% chi phí tìm kiếm dùng LLM mà không mất độ chính xác [[2026-12-01_radar_DoorDash_reduced_LLM_search_co|nguồn]].
- Không cần mô hình lớn cho mọi bước: uỷ thác từng phần tác vụ cho mô hình rẻ theo vết thực thi (partial routing) [[2026-11-27_radar_Partial_Routing_Trace-Tuned_De|nguồn]]; một System-1 dùng chung cho các điểm quyết định của workflow agent [[2026-11-21_radar_Thinking_Fast_Anywhere_One_Sys|nguồn]]; hợp nhất expert gating, cascade và điều phối agent [[2026-11-28_radar_Not_Every_Input_Needs_Everythi|nguồn]].
- Tối ưu theo ngân sách: chọn ví dụ in-context dưới ngân sách token [[2026-11-21_radar_The_ROI_of_Small_Examples_Opti|nguồn]]; tinh chỉnh pipeline LLM nhiều tầng theo ngữ cảnh và chi phí [[2026-11-27_radar_No_Fixed_Configuration_Is_Best|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt (chi tiết)|Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt — chi tiết]]

## Nguồn (6)
- [[2026-11-28_radar_Not_Every_Input_Needs_Everythi|Not Every Input Needs Everything: Unifying Expert Gating, Model Cascades, and Agent Orchestration]] · [link](https://arxiv.org/abs/2611.34112) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Partial_Routing_Trace-Tuned_De|Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows]] · [link](https://arxiv.org/abs/2611.33402) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_No_Fixed_Configuration_Is_Best|No Fixed Configuration Is Best: Context- and Cost-Aware Tuning of LLM Pipelines, with an Application to Schema Matching and Mapping]] · [link](https://arxiv.org/abs/2611.31864) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Thinking_Fast_Anywhere_One_Sys|Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow]] · [link](https://arxiv.org/abs/2611.23751) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_The_ROI_of_Small_Examples_Opti|The ROI of Small Examples: Optimizing In-Context Learning Under Token Budgets]] · [link](https://arxiv.org/abs/2611.24971) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_DoorDash_reduced_LLM_search_co|DoorDash reduced LLM search costs by 98% without losing accuracy]] · [link](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) · 📅 Mon, 30 Nov 2026 18:11:45 +0000
