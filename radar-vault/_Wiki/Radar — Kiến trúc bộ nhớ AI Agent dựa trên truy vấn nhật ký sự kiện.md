---
aliases: ["Agent Memory", "The Bitter Lesson", "SQL", "Event Log"]
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-06'
---

# Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-06

## Điểm chính

- Các mô hình AI hiện tại gặp hiện tượng "mất trí nhớ xuôi" (anterograde amnesia), không thể tự duy trì bộ nhớ dài hạn qua các phiên làm việc.
- Nghiên cứu ứng dụng nguyên lý "The Bitter Lesson" chỉ ra rằng cho phép [[AI Agent]] tự chạy truy vấn SQL và tìm kiếm trên nhật ký sự kiện (event log) mang lại hiệu quả tương đương hoặc vượt trội so với các hệ thống bộ nhớ chuyên biệt.
- Các hệ thống bộ nhớ truyền thống làm thất thoát thông tin do nén dữ liệu quá sớm; phương pháp mới hoãn việc nén thông tin cho đến thời điểm truy vấn (query time).
- Đề xuất kiến trúc bộ nhớ sử dụng hệ thống phân cấp các chế độ xem trích xuất (derived views) trên một nhật ký sự kiện bất biến (immutable event log).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện (chi tiết)|Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện — chi tiết]]

## Nguồn (1)
- [[2026-12-06_radar_The_bitter_lesson_for_agent_me|The bitter lesson for agent memory]] · [link](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · 📅 Sun, 06 Dec 2026 00:06:28 +0000

## Liên quan
- [[Radar — Hệ thống bộ nhớ & Cơ sở dữ liệu vector cho AI Agent]]