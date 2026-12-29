---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Kiến trúc robot AstraBrain-Agent phục vụ tương tác trực tiếp và liên tục với — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiến trúc robot AstraBrain-Agent phục vụ tương tác trực tiếp và liên tục với]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Hầu hết các hệ thống robot agentic hiện nay được thiết kế cho các tác vụ thao tác đơn lẻ, có thể tạm dừng để "suy nghĩ". Tuy nhiên, robot đảm nhận vai trò chủ động trong không gian công cộng (như chào đón khách hàng, dẫn đường) phải vận hành liên tục trong môi trường đổi thay, nơi con người có thể xen vào hoặc đổi yêu cầu bất kỳ lúc nào. Bài báo (arXiv:2612.30173v1) ra mắt kiến trúc AstraBrain-Agent nhằm đáp ứng yêu cầu này.

AstraBrain-Agent chia hệ thống thành hai luồng xử lý riêng biệt: System 1 vận hành ở tần số cao đảm nhiệm giao tiếp giọng nói thời gian thực và các phản ứng an toàn tức thì; System 2 vận hành ở tần số thấp hơn để lập kế hoạch tổng thể. Nền tảng áp dụng cơ chế quản lý bộ nhớ sự kiện và gán quyền nhân quả đối với các đầu ra, đảm bảo nếu người dùng cắt ngang hay thay đổi ý định khi robot đang suy luận, quyết định cũ đã lạc hậu sẽ bị hủy bỏ ngay lập tức mà không làm đứt đoạn hành vi của robot.

---

## Nguồn (1)
- [[2026-12-22_radar_AstraBrain-Agent_Real-Time_Age|AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles]] · [link](https://arxiv.org/abs/2612.30173) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
