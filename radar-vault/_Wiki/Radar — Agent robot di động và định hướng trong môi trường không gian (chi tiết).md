---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Agent robot di động và định hướng trong môi trường không gian — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Agent robot di động và định hướng trong môi trường không gian]] · 5 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

[[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|Hệ thống agent]] dành cho robot di động trong gia đình và môi trường phức tạp đòi hỏi sự phối hợp giữa nhận thức không gian và lập kế hoạch linh hoạt:
- [[Radar — Agent robot di động và định hướng trong môi trường không gian|MobileRUA]] chiếu mặt nạ tầm với của tay máy lên góc nhìn của đầu robot, xây dựng bản đồ 3D thời gian thực qua SLAM và ghép nối các hành động nguyên mẫu (primitives) cấp cao và cấp thấp, giúp robot vừa duy trì điều khiển tần số cao vừa không mất bối cảnh không gian toàn cục.
- PRUDENT-Nav giải quyết bài toán điều hướng liên tục bằng cách sử dụng bộ nhớ Scene Notes để ghi lại lý do thất bại ở các lần thử trước, từ đó loại bỏ các góc nhìn không khả thi và tối ưu hóa chi phí khám phá môi trường.
- Hy-Embodied-Apexio-1.0 tách biệt tầng Cognition-Sys2 (chỉ kích hoạt khi có sự cố hoặc yêu cầu lập kế hoạch phức tạp) với tầng PerAction (gồm các chuyên gia dự đoán, nhận thức và hành động dạng Mixture-of-Transformers chạy liên tục). Cách tiếp cận này giúp robot phản ứng tức thì với môi trường mà không tốn kém chi phí tính toán LLM/VLM cho mỗi bước đi.
- C-WARP khắc phục điểm yếu của định vị thị giác khi mục tiêu khuất khỏi tầm nhìn của xe tự hành không holonomic. Mô hình học cách dự đoán xác suất chính xác của vị trí đích, nếu độ tin cậy thấp, robot sẽ chủ động di chuyển đến các góc quay giúp thu thập thêm thông tin thay vì đi mù mù tịt.
- Bài báo về truy vấn chủ động (active querying) sử dụng phân bố niềm tin có trọng số (weighted belief) để tính toán chính xác lượng thông tin sẽ thu được từ câu hỏi, tránh việc hỏi vô tội vạ làm gián đoạn nhiệm vụ.

---

## Nguồn (5)
- [[2026-12-10_radar_When_and_What_to_Query_in_Robo|When and What to Query in Robot Task Planning under Partial Observability]] · [link](https://arxiv.org/abs/2612.14322) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_PRUDENT-Nav_A_Deliberative_Har|PRUDENT-Nav: A Deliberative Harness for Reliable Lifelong Embodied Navigation]] · [link](https://arxiv.org/abs/2612.14496) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_MobileRUA_An_Agent_Framework_f|MobileRUA: An Agent Framework for Household Mobile Manipulation]] · [link](https://arxiv.org/abs/2612.14377) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_Hy-Embodied-Apexio-10_Always-O|Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations]] · [link](https://arxiv.org/abs/2612.13810) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_C-WARP_Confidence-Aware_World-|C-WARP: Confidence-Aware World-Action-Reward Prediction for Long-Range Visual Servoing on Nonholonomic Robots]] · [link](https://arxiv.org/abs/2612.13812) · 📅 Thu, 10 Dec 2026 00:00:00 -0500