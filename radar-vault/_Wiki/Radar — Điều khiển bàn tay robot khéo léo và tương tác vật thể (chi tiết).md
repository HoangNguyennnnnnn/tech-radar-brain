---
type: note
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-25'
---

# Điều khiển bàn tay robot khéo léo và tương tác vật thể — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể]] · 7 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các nghiên cứu tập trung vào việc tối ưu hóa khả năng thao tác khéo léo và tương tác xúc giác tinh vi cho bàn tay robot nhiều ngón:
- [[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể|TACT]] khắc phục hạn chế của việc học mô phỏng khi gặp vật thể có ma sát hoặc khối lượng ngoài tập huấn luyện. Bằng cách định hình lại thành phần nhiễu dọc theo trục lực, TACT cho phép điều chỉnh lực kẹp linh hoạt theo phản hồi từ cảm biến đầu ngón tay.
- [[Radar — Điều khiển bàn tay robot khéo léo và tương tác vật thể|DexCoRe]] giải quyết sự bất tương thích về hình thái giữa tay người và tay robot trong điều khiển từ xa. Nhờ huấn luyện ngoại tuyến với đồ thị tương tác có bộ nhớ tiếp xúc, DexCoRe dự đoán hành vi chính xác và duy trì tốc độ xử lý dưới 1 ms.
- DaP chứng minh rằng thay vì huấn luyện chính sách mới, một agent viết mã có thể phân tách tập dữ liệu thao tác cũ thành các mẩu chuyển động tiếp xúc nhỏ và lắp ghép chúng lại để hoàn thành nhiệm vụ phức tạp trên các vật thể chưa từng thấy với tỷ lệ thành công 80%.
- UGP tích hợp khả năng tính toán độ khả thi của cả tay máy lẫn bàn tay khéo léo trong không gian có chướng ngại vật, khắc phục tình trạng tạo tư thế gắp đúng trên vật thể đơn lẻ nhưng không thể vươn tới trong thực tế.
- Nhóm nghiên cứu về DLOs phát minh phương pháp trường ảo chọn lọc tham số để xác định độ cứng uốn/xoắn và khối lượng không đồng nhất của dây cáp/dây thép dựa trên mô hình Cosserat rod.
- Thử nghiệm người dùng (N=24) của nghiên cứu về DoR cho thấy robot có bậc tự do dư thừa cao cung cấp nhiều không gian thao tác nhưng tăng tải trọng nhận thức của người dạy.
- Tổng quan về Contact-Centric Intelligence đề xuất khung làm việc mới coi xúc giác là quá trình thu thập bằng chứng chủ động thông qua hành động khám phá.

---

## Nguồn (7)
- [[2026-12-10_radar_Targeted_Identification_of_Spa|Targeted Identification of Spatially Varying Mechanical Parameters in Deformable Linear Objects]] · [link](https://arxiv.org/abs/2612.14008) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_TACT_Tactile_Adaptive_Control_|TACT: Tactile Adaptive Control by Tuning Generative Noise for Dexterous Hands]] · [link](https://arxiv.org/abs/2612.14276) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Investigating_the_Impact_of_Ro|Investigating the Impact of Robot Degree of Redundancy on Learning from Demonstration]] · [link](https://arxiv.org/abs/2612.14345) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_DexCoRe_Hand-Only_Dexterous_Re|DexCoRe: Hand-Only Dexterous Retargeting from Offline Hand--Object Interactions]] · [link](https://arxiv.org/abs/2612.14623) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Dataset_as_Policy_Generalizing|Dataset as Policy: Generalizing Dexterity through Agentic Composition]] · [link](https://arxiv.org/abs/2612.14378) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Contact-Centric_Intelligence_f|Contact-Centric Intelligence for Physical AI: Action-Dependent Perception, Embodied Learning, and Predictive Robotic Manipulation]] · [link](https://arxiv.org/abs/2612.13773) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Unified_Grasp_Planning_Feasibi|Unified Grasp Planning: Feasibility-Aware Refinement for Dexterous Grasping]] · [link](https://arxiv.org/abs/2612.14616) · 📅 Thu, 10 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Công nghệ Robot và Điều khiển tự hành]]
- [[Radar — Phân rã tác vụ thao tác hai tay theo độ kết nối thời gian]]
- [[Radar — Học kỹ năng thao tác khéo léo và tự thích ứng cho robot]]