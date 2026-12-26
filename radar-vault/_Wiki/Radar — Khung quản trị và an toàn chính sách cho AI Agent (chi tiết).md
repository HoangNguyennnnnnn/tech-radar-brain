---
type: note
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-26'
---

# Khung quản trị và an toàn chính sách cho AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Khung quản trị và an toàn chính sách cho AI Agent]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Hai nghiên cứu mới đề xuất các giải pháp quản trị và bảo mật toàn diện cho hệ thống [[AI Agent]] khi tương tác với công cụ bên ngoài:
- **[[Radar — Khung quản trị và an toàn chính sách cho AI Agent|AgenticRei]] (Bài 19):** Xử lý [[Radar — Quản trị và an toàn AI|rủi ro]] [[AI Agent]] bị thao túng qua câu lệnh (prompt injection) để thực hiện các hành động vượt quá thẩm quyền. Hệ thống tích hợp với OpenClaw, tách chính sách an toàn ra khỏi mã ứng dụng, giúp việc cập nhật và kiểm toán độc lập dễ dàng hơn. Hệ thống sử dụng chứng thư số được ký bởi các bên phát hành tin cậy thay vì tin vào khẳng định từ agent, kết hợp bộ lý giải ontology để đưa ra giải trình minh bạch cho mỗi quyết định phân quyền.
- **Agent Control as Code / ACaC (Bài 20):** Giải quyết tình trạng phân mảnh quy tắc vận hành khiến agent bị mất kiểm soát hoặc chặn nhầm các hành động hợp lệ (authority drift / discretion loss). ACaC định nghĩa hợp đồng độc lập dựa trên 4 thành phần $N = (H, M, T, O)$. Kiểm thử trên Cedar, Python và TLA+/TLC ghi nhận việc phát hiện 100% các lỗi vi phạm an toàn, loại bỏ hoàn toàn tình trạng leo thang sai lệch khi phát lại dữ liệu nhật ký thực tế trên LLM.

---

## Nguồn (2)
- [[2026-12-04_radar_AgenticReiA_Holistic_Security_|AgenticRei:A Holistic Security Framework for Agentic AI Systems]] · [link](https://arxiv.org/abs/2612.04095) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Agent_Control_as_Code_A_Declar|Agent Control as Code: A Declarative Specification for Cross-Plane Agent Governance]] · [link](https://arxiv.org/abs/2612.03493) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Bảo mật và Kiểm soát AI Agent]]