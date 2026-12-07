---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt]] · 7 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một tin và 5 bài arXiv về giảm chi phí chạy LLM và agent.

- Hợp nhất expert gating, model [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|cascade]] và [[Radar — Hệ đa agent — điều phối, quản trị, thông đồng và đánh giá|điều phối agent]] thành một khung tính toán có điều kiện — không phải đầu vào nào cũng cần chạy toàn bộ mô hình/agent. [[2026-11-28_radar_Not_Every_Input_Needs_Everythi|nguồn]]
- Partial routing: uỷ thác từng phần của tác vụ agentic cho mô hình rẻ hơn dựa trên vết thực thi — một tác vụ thường lẫn bước dễ và khó nên chọn một mô hình cho cả tác vụ là lãng phí. [[2026-11-27_radar_Partial_Routing_Trace-Tuned_De|nguồn]]
- Không cấu hình cố định nào tốt nhất: tinh chỉnh theo ngữ cảnh và chi phí cho pipeline LLM nhiều tầng, áp dụng cho khớp và ánh xạ schema. [[2026-11-27_radar_No_Fixed_Configuration_Is_Best|nguồn]]
- Một System-1 dùng chung cho mọi điểm quyết định trong workflow agent — gọi mô hình lớn ở mọi bước tốn chi phí và độ trễ dù nhiều bước chỉ chọn giữa vài ứng viên đã biết. [[2026-11-21_radar_Thinking_Fast_Anywhere_One_Sys|nguồn]]
- 'ROI của ví dụ nhỏ': tối ưu in-context learning dưới ngân sách token cố định, vì prompt dài làm tăng chi phí và độ trễ. [[2026-11-21_radar_The_ROI_of_Small_Examples_Opti|nguồn]]
- [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|DoorDash]] giảm 98% chi phí tìm kiếm dùng LLM mà không mất độ chính xác (227 điểm HN). [[2026-12-01_radar_DoorDash_reduced_LLM_search_co|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|tối ưu prompt]].

- [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|DualBO]]: [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|tối ưu prompt]] hộp đen bằng sinh ứng viên đa dạng và [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|tối ưu Bayes]] gắn cả ngữ nghĩa lẫn hành vi [[2026-12-03_radar_DualBO_Diversity-Aware_Candida|nguồn]]

## Nguồn (7)
- [[2026-12-03_radar_DualBO_Diversity-Aware_Candida|DualBO: Diversity-Aware Candidate Generation and Semantics-Behavior Coupled Bayesian Optimization for Prompt Search]] · [link](https://arxiv.org/abs/2612.02673) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Not_Every_Input_Needs_Everythi|Not Every Input Needs Everything: Unifying Expert Gating, Model Cascades, and Agent Orchestration]] · [link](https://arxiv.org/abs/2611.34112) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Partial_Routing_Trace-Tuned_De|Partial Routing: Trace-Tuned Delegation for Resource-Efficient Agentic Workflows]] · [link](https://arxiv.org/abs/2611.33402) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_No_Fixed_Configuration_Is_Best|No Fixed Configuration Is Best: Context- and Cost-Aware Tuning of LLM Pipelines, with an Application to Schema Matching and Mapping]] · [link](https://arxiv.org/abs/2611.31864) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Thinking_Fast_Anywhere_One_Sys|Thinking Fast, Anywhere: One System-1 for the Decision Points of Any Agent Workflow]] · [link](https://arxiv.org/abs/2611.23751) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_The_ROI_of_Small_Examples_Opti|The ROI of Small Examples: Optimizing In-Context Learning Under Token Budgets]] · [link](https://arxiv.org/abs/2611.24971) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_DoorDash_reduced_LLM_search_co|DoorDash reduced LLM search costs by 98% without losing accuracy]] · [link](https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/) · 📅 Mon, 30 Nov 2026 18:11:45 +0000