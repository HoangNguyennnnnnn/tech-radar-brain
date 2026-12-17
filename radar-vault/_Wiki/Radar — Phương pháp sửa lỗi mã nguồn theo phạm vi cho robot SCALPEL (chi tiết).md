---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-17
status: draft
source_count: 1
---

# Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp sửa lỗi mã nguồn theo phạm vi cho robot SCALPEL]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Khi triển khai robot thực tế, việc sửa một lỗi phát sinh thường dẫn đến nguy cơ làm hỏng các kỹ năng đã hoạt động ổn định trước đó. Thử nghiệm trên bộ chuẩn LIBERO ghi nhận 73,3% các chỉnh sửa chính sách mã nguồn can thiệp vào các hàm không liên quan và gần một nửa trường hợp gây ra lỗi gãy (regression). Hơn nữa, việc xác minh lại toàn bộ hệ thống trên robot vật lý tốn tới 73,1% thời gian.

Giải pháp SCALPEL (SCoped Action-Level Patching and Evaluation Loop) giải quyết rủi ro này bằng cách đồng bộ phạm vi xác minh với phạm vi thay đổi. Hệ thống đóng đóng băng toàn bộ trọng số mô hình, chỉ thực hiện sửa đổi đúng hàm hành động gây ra lỗi và thiết lập điều kiện áp dụng vật lý minh bạch. Quá trình kiểm thử sau đó chỉ tập trung vào hàm vừa vá, đối chiếu với điều kiện đầu vào của hành động tiếp theo, đồng thời chỉ chạy lại lỗi hiện tại và 1/3 mẫu thành công trong quá khứ. Kết quả thử nghiệm trên các bộ chuẩn LIBERO, LIBERO-PRO và RoboDojo giúp giảm thời gian lặp lên tới 58,1% (từ 289 phút xuống 121,2 phút trên COAP) và cải thiện hiệu suất thành công của robot.

---

## Nguồn (1)
- [[2026-12-17_radar_SCALPEL_a_SCoped_Action-Level_|SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies]] · [link](https://arxiv.org/abs/2612.23648) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
