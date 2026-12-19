---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Kiểm chứng chính xác mã máy giao thức Signal bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Kiểm chứng chính xác mã máy giao thức Signal bằng AI]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Báo cáo khoa học (arXiv:2612.26424v1) công bố bước tiến mới trong việc áp dụng AI vào xác minh hình thức (formal verification) phần mềm thực tế ở cấp độ mã máy. Đội ngũ nghiên cứu giới thiệu AlphaProof Code — một khung làm việc cho phép các nhà khoa học và agent AI cùng hợp tác xây dựng các đặc tả toán học trong hệ trợ lý chứng minh Lean, sau đó các agent tự động sẽ viết mã chứng minh được máy tính kiểm tra tuyệt đối.

Hệ thống đã chứng minh thành công các thuộc tính bảo mật cốt lõi trên mã máy đã biên dịch (không qua chỉnh sửa) của `libsignal` — thư viện tham chiếu của giao thức bảo mật Signal. Toàn bộ hồ sơ chứng minh gồm khoảng 4,0 triệu dòng mã Lean, vận hành trên 15.000 dòng đặc tả chuyên biệt do chuyên gia con người thẩm định và 15.000 dòng mã hóa ngữ nghĩa kiến trúc Arm. Đây là công trình đầu tiên chứng minh được tính an toàn bảo mật trên [[Radar — Năng lực mới của LLM — mã máy, code golf, FPGA, minh hoạ bằng code|mã máy]] thực tế của một giao thức mật mã đang được triển khai diện rộng.

---

## Nguồn (1)
- [[2026-12-18_radar_Formally_Verifying_Signals_Sec|Formally Verifying Signal's Security at the Machine-Code Level]] · [link](https://arxiv.org/abs/2612.26424) · 📅 Thu, 17 Dec 2026 00:00:00 -0500