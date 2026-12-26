---
aliases:
- DuoGate
- Action Control
- Context Adaptation
- MiniMax M2.7
- Execution Feedback
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-22'
---

# Khung DuoGate kiểm soát hành động và ngữ cảnh cho AI Agent

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- DuoGate là khung kết hợp kiểm soát hành động (action control) và thích ứng ngữ cảnh tự chọn (context adaptation) dựa trên phản hồi thực thi.
- Nhánh hành động (Action branch): kiểm tra đề xuất hành động với bằng chứng hiện có, điều hướng khắc phục lỗi và lưu phản hồi sửa lỗi.
- Nhánh ngữ cảnh (Context branch): lọc các bài học kinh nghiệm, kiểm định qua các bước biên tập trước khi đưa vào tập quy tắc (playbook) cho các prompt sau.
- Tăng tỷ lệ hoàn thành tác vụ trung bình trên 3 bộ tiêu chuẩn [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy|AppWorld]], $\tau^2$-Bench và Terminal-Bench 2.
- Với mô hình MiniMax M2.7, DuoGate nâng tỷ lệ hoàn thành tác vụ [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy|AppWorld]] từ 60.7% lên 69.2% và hoàn thành kịch bản từ 41.7% lên 54.2%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung DuoGate kiểm soát hành động và ngữ cảnh cho AI Agent (chi tiết)|Khung DuoGate kiểm soát hành động và ngữ cảnh cho AI Agent — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_DuoGate_Action_and_Context_Con|DuoGate: Action and Context Control for Reliable Language Agents]] · [link](https://arxiv.org/abs/2612.29806) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Khung DuetHarness đồng tối ưu hóa Agent và Môi trường chạy]]