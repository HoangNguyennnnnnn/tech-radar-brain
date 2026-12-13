---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Giám sát, lọc an toàn và tự cải thiện chính sách robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot]] · 7 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Đảm bảo an toàn và khả năng tự nâng cấp liên tục là yếu tố cốt lõi cho robot hoạt động thực tế:
- [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot|EXSM]] đóng vai trò mô hình tự nhận thức vật lý biên dịch sẵn cho các mô hình nền tảng embodied. EXSM cập nhật trực tuyến thông số mô-men, khối lượng và sai số cảm biến với tốc độ dưới 0.21 ms/bước, tương thích với các mô hình VLA từ 0.9B đến 7.67B tham số.
- HARP và FLUTE: HARP dùng VLM đánh giá lại quỹ đạo hoạt động đã qua để tìm ra điểm gây ra rủi ro hoặc thất bại, từ đó chuyển thành dữ liệu giám sát cho chính sách thực thi tiếp theo. Kết hợp với FLUTE (bộ đánh giá nhìn trước Foresight Critic), hệ thống chọn ra phương án tối ưu nhất thông qua Best-of-N.
- APE chia nhỏ việc giám sát tiến độ thao tác robot cho 3 agent: theo dõi tay gắp, trạng thái vật thể và tiếp xúc vật lý. Sự kết hợp này giải quyết điểm yếu của các bộ đánh giá truyền thống vốn chỉ nhìn vào giao diện tổng thể của cảnh quan.
- ESIMoF sử dụng tối ưu hóa lồi per-sample để chỉnh sửa nhẹ quỹ đạo chuyển động của robot redundant, loại bỏ nguy cơ tự va chạm hoặc va chạm môi trường trước khi gửi lệnh xuống phần cứng.
- [[Radar — Giám sát, lọc an toàn và tự cải thiện chính sách robot|DRIVE]] hỗ trợ quyết định triển khai chính sách robot bằng cách tính toán khoảng cách hiệu năng tối đa có thể xảy ra giữa chính sách được chọn và chính sách tốt nhất, giúp tối ưu thời gian thử nghiệm trên robot thực.
- PPR trích xuất hàm toán học độ nhạy giữa chính sách và giá trị (policy-to-value) để tạo ra trường hiệu chỉnh hành động residual, cho phép kỹ sư tăng giảm mức độ can thiệp trực tiếp bằng tham số scaling.
- FCI-F ứng dụng lý thuyết học motor để phân bổ lỗi về đúng module gây ra (nhận thức, động lực học hay điều khiển), bảo vệ các module đúng không bị suy giảm hiệu năng.

---

## Nguồn (7)
- [[2026-12-10_radar_Ranking_Is_Not_Deciding_Anytim|Ranking Is Not Deciding: Anytime Regret Guarantees for Robot Policy Deployment]] · [link](https://arxiv.org/abs/2612.13815) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Principal_Policy_Refinement|Principal Policy Refinement]] · [link](https://arxiv.org/abs/2612.14365) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Locking_and_Unlocking_Modules_|Locking and Unlocking Modules: Contextual Inference From Motor Learning for Adaptive Agents]] · [link](https://arxiv.org/abs/2612.14069) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_HARP_Hindsight_Reflection_Auto|HARP: Hindsight Reflection Autonomously Improves Robot Policies]] · [link](https://arxiv.org/abs/2612.13865) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_EXSM_A_Compiled_Physical_Self-|EXSM: A Compiled Physical Self-Model Framework for Embodied Foundation Models]] · [link](https://arxiv.org/abs/2612.14455) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_ESIMoF_Embodied_Safety-Informe|ESIMoF: Embodied Safety-Informed Motion Filtering for Robot Manipulators]] · [link](https://arxiv.org/abs/2612.14562) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Agentic_Progress_Estimation_fo|Agentic Progress Estimation for Robotic Tasks]] · [link](https://arxiv.org/abs/2612.13848) · 📅 Thu, 10 Dec 2026 00:00:00 -0500