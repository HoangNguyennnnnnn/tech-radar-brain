---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-22
---

# Nghiên cứu & Khung phát triển AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu & Khung phát triển AI Agent]] · 6 nguồn · 🗓 2026-07-22

## Tổng hợp đầy đủ

- **Tái hiện chính xác phiên chạy của Agent với [[Radar — Nghiên cứu & Khung phát triển AI Agent|agrepl]]:** Các hệ thống [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] kết hợp LLM với các công cụ và API bên ngoài thường có tính [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] cao do sự biến động của việc lấy mẫu LLM, trạng thái API bên ngoài, tiêu đề hạ tầng CDN và nhiễu môi trường thực thi. Khung công cụ `agrepl` (viết bằng Go, mã nguồn mở theo giấy phép MIT) giải quyết vấn đề này bằng cách chặn tất cả các tương tác bên ngoài ở tầng vận chuyển thông qua một proxy man-in-the-middle (MITM), tuần tự hóa chúng thành các vết thực thi (execution traces) có cấu trúc, và phát lại (replay) chúng trong một môi trường cô lập hoàn toàn không có truy cập mạng bên ngoài. Thử nghiệm trên 5 khối lượng công việc cho thấy độ trung thực tái hiện đạt F = 1.0 và giảm 98.3% độ trễ trung vị mỗi bước.
- **[[Radar — Nghiên cứu & Khung phát triển AI Agent|PhysAgent]] - Tạo video chuẩn vật lý:** Khung tác nhân phản hồi [[Radar — Nghiên cứu & Khung phát triển AI Agent|PhysAgent]] đóng vòng lặp giữa việc tạo chương trình vật lý, [[Radar — Học máy cho khoa học và kỹ thuật — PINN, toán tử nơ-ron, mô phỏng vật lý|mô phỏng vật lý]], xác minh theo từng giai đoạn và sửa chữa chương trình có mục tiêu. Thay vì dự đoán một lần (one-shot) dễ thất bại, PhysAgent coi mỗi chương trình vật lý là một giả thuyết có thể thực thi, giúp kiểm soát tốt hơn các tham số vật lý phức tạp, các quỹ đạo chuyển động nhiều giai đoạn và các tương tác chính xác của vật thể trong video được tạo ra.
- **AgentBrew - Chuyển giao tri thức không cần huấn luyện:** Nghiên cứu đề xuất phương pháp chưng cất trải nghiệm tương tác của mô hình giáo viên mạnh vào một bộ nhớ ngoài bền vững cho mô hình học sinh yếu tại thời điểm kiểm thử (test-time) mà không cần cập nhật trọng số mạng, nhãn thực tế hay sự can thiệp trực tiếp của giáo viên. Hệ thống gồm hai phần: vòng lặp giáo viên-Ralph (chuyển đổi các thất bại của học sinh thành các ghi chú được môi trường xác thực) và tổng hợp nhận thức học sinh (hiệu chuẩn tri thức của giáo viên phù hợp với mức độ vận hành của học sinh yếu).
- **JIT-Memory - An toàn chủ động cho robot:** Khung bộ nhớ tự tiến hóa Just-In-Time (JIT-Memory) giúp các tác nhân robot tự hành xử lý các mối nguy hiểm phát sinh động trong quá trình tương tác vòng lặp kín mà không cần dùng đến các rào chắn an toàn làm đình trệ tiến trình công việc. Khung gồm Đồ thị niềm tin cấu trúc liên kết [[Radar — Quản trị và an toàn AI|rủi ro]] (RSG) để [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|theo dõi trạng thái]] an toàn dưới góc nhìn bán phần, Bộ nhớ thực tế dựa trên tác nhân để dự đoán [[Radar — Quản trị và an toàn AI|rủi ro]], và Bộ nhớ trải nghiệm để đưa vào các kỹ năng siêu việt (Meta-[[Radar — Tùy chỉnh và Mở rộng Khả năng AI|Skills]]) giúp giảm thiểu [[Radar — Quản trị và an toàn AI|rủi ro]] mà vẫn bảo toàn tiến độ công việc.
- **[[Radar — Nghiên cứu & Khung phát triển AI Agent|Lomekwi]] & Nguyên lý không đồng nhất ([[Radar — Nghiên cứu & Khung phát triển AI Agent|Nonuniformity Principle]]):** 
  - Nghiên cứu *[[Radar — Nghiên cứu & Khung phát triển AI Agent|Lomekwi]]* phân rã quá trình khám phá công cụ của [[AI Agent]] thành ba yếu tố: tò mò (khả năng tìm ra các bộ phận cần thiết), nhận diện (khả năng tìm ra quy trình tạo công cụ) và hiệu quả (khả năng sử dụng công cụ sau khi tạo). Kết quả cho thấy khả năng nhận diện tỷ lệ nghịch với kích thước mô hình trong một số trò chơi tổ hợp.
  - Nghiên cứu *Nonuniformity Principle* giải quyết bài toán tối ưu hóa vị trí giám sát của con người trong các quy trình làm việc dài của AI. Nguyên lý này chỉ ra rằng lịch trình tối ưu là đặt các giai đoạn giám sát của con người với các khoảng cách tăng dần (non-decreasing gaps) dọc theo quy trình công việc, giúp tối đa hóa sự hài lòng của người dùng và giảm thiểu [[Radar — AI và việc làm — lập trình viên, freelancer, tổ chức|việc làm]] lại cũng như lượng token tiêu thụ.

---

## Nguồn (6)
- [[2026-07-21_radar_Deterministic_Replay_for_AI_Ag|Deterministic Replay for AI Agent Systems]] · [link](https://arxiv.org/abs/2607.16200) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_PhysAgent_Reflective_Agentic_P|PhysAgent: Reflective Agentic Physics Control for Physically Plausible Video Generation]] · [link](https://arxiv.org/abs/2607.16355) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_AgentBrew_Lifelong_Knowledge_B|AgentBrew: Lifelong Knowledge Brewing from Strong Teachers to Weak LLM Agents]] · [link](https://arxiv.org/abs/2607.16851) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Self-Evolving_Just-In-Time_Mem|Self-Evolving Just-In-Time Memory for Proactive Embodied Safety]] · [link](https://arxiv.org/abs/2607.16247) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Lomekwi_Resource-Bounded_Tool_|Lomekwi: Resource-Bounded Tool Discovery in LLM Agents]] · [link](https://arxiv.org/abs/2607.16961) · 📅 Tue, 21 Jul 2026 00:00:00 -0400
- [[2026-07-21_radar_Nonuniformity_Principle_in_Hum|Nonuniformity Principle in Human-AI Coworking]] · [link](https://arxiv.org/abs/2607.16530) · 📅 Tue, 21 Jul 2026 00:00:00 -0400