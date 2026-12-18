---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Điều khiển Cân bằng Hệ thống Robot Vũ trụ Trên Nền Di chuyển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển Cân bằng Hệ thống Robot Vũ trụ Trên Nền Di chuyển]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Các nhiệm vụ robot vũ trụ tự do (như dọn rác vũ trụ hay sửa chữa vệ tinh trên quỹ đạo) đòi hỏi phải được mô phỏng môi trường vi trọng lực không ma sát trên mặt đất. Thay vì xây dựng các nhà xưởng sàn phẳng cực kỳ tốn kém, dự án **Rootless-3** của ESA sử dụng một chân đế tự động cân bằng để triệt tiêu độ nghiêng gồ ghề của mặt sàn thường. 
Bài báo trình bày giải pháp điều khiển cho chân đế Stewart 3 độ tự do này. Nhóm nghiên cứu đã thử nghiệm hai thuật toán điều khiển kháng nhiễu cao cấp là H-infinity và SMC để so sánh với bộ điều khiển PID kinh điển. Kết quả thực nghiệm khẳng định cả hai phương pháp mới không chỉ dập tắt các dao động nhanh hơn gấp nhiều lần mà còn duy trì độ phẳng tuyệt đối ở trạng thái tĩnh với sai số nhỏ hơn $0.001^\circ$, mở ra giải pháp thử nghiệm thiết bị vũ trụ chi phí thấp.

---

## Nguồn (1)
- [[2026-12-18_radar_Robust_Leveling_Control_for_a_|Robust Leveling Control for a Mobile Free-Floating Testbed]] · [link](https://arxiv.org/abs/2612.26312) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
