---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["chọn dữ liệu", "dữ liệu tổng hợp", "gán nhãn", "persona", "bất đồng gán nhãn", "taxonomy"]
updated: 2026-12-04
status: draft
source_count: 4
---

# Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI

> 🔬 Nghiên cứu · 4 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Chọn dữ liệu: mô hình proxy nhỏ xếp hạng dữ liệu khác mô hình đích lớn — dùng bandit để hiệu chỉnh sai lệch [[2026-11-28_radar_When_the_Proxy_Is_Wrong_Mismat|nguồn]].
- Dữ liệu tổng hợp: tăng đa dạng phong cách cho prompt người dùng tổng hợp bằng ngân hàng persona (PersonaFactory) [[2026-11-28_radar_PersonaFactory_Stylistic_User_|nguồn]].
- Gán nhãn có AI hỗ trợ: tiền gán nhãn do AI sinh có thể neo người gán vào tiên nghiệm của mô hình, làm mất bất đồng có giá trị [[2026-11-21_radar_Does_AI_Assistance_Preserve_or|nguồn]].
- Coi bất đồng lặp lại giữa người gán nhãn là dấu hiệu lỗi của bộ nhãn: LLM dò, chuyên gia quyết [[2026-12-03_radar_LLMs_Probe_Experts_Decide_Disa|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI (chi tiết)|Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI — chi tiết]]

## Nguồn (4)
- [[2026-12-03_radar_LLMs_Probe_Experts_Decide_Disa|LLMs Probe, Experts Decide: Disagreement-Guided Taxonomy Refinement]] · [link](https://arxiv.org/abs/2612.02935) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_When_the_Proxy_Is_Wrong_Mismat|When the Proxy Is Wrong: Mismatch-Corrected Bandits for Adaptive Data Sampling]] · [link](https://arxiv.org/abs/2611.34707) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_PersonaFactory_Stylistic_User_|PersonaFactory: Stylistic User Prompt Augmentation with Synthetic Persona Bank]] · [link](https://arxiv.org/abs/2611.34785) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Does_AI_Assistance_Preserve_or|Does AI Assistance Preserve or Collapse Disagreement? A Study of Pre-Annotations in Ambiguous Video Labeling]] · [link](https://arxiv.org/abs/2510.21798) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
