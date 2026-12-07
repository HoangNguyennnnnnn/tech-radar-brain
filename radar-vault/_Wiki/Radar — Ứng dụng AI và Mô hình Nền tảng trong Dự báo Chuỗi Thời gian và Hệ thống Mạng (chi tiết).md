---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-05
---

# Ứng dụng AI và Mô hình Nền tảng trong Dự báo Chuỗi Thời gian và Hệ thống Mạng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ứng dụng AI và Mô hình Nền tảng trong Dự báo Chuỗi Thời gian và Hệ thống Mạng]] · 5 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Ứng dụng mô hình AI và LLM vào xử lý chuỗi thời gian và hệ thống vận hành thực tế đạt nhiều tiến bộ quan trọng. Trong dự báo chuỗi thời gian đa phương thức, G2GTS (bài 15) giải quyết vấn đề nhiễu văn bản bằng cách phân tách thông tin ngữ nghĩa thành hai luồng: mô tả thực tế (grounding) và hướng dẫn dự báo (guidance). Kết hợp với hàm mất mát DNI và cơ chế cổng nhận biết nhiễu, G2GTS vượt qua các phương pháp cơ sở trên 8 bài toán dự báo thuộc 9 lĩnh vực trên benchmark Time-MMD. Trong mảng nông nghiệp, bài báo số 47 xây dựng bộ dữ liệu giá APMC tại Ấn Độ (10 loại cây trồng, 2024–2025) và chứng minh [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] tảng [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|chuỗi thời gian]] zero-shot [[Radar — Ứng dụng AI và Mô hình Nền tảng trong Dự báo Chuỗi Thời gian và Hệ thống Mạng|Toto 2.0]] vượt trội so với các mô hình học sâu truyền thống trong việc [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|cảnh báo sớm]] biến động giá từ 7 đến 120 ngày.

Đối với hạ tầng mạng và logistics, bài báo 50 giới thiệu khung ARES (Agentic Reliability-aware Edge-cloud Scheduling) giúp lập lịch cho các vi dịch vụ của [[AI Agent]] giữa thiết bị biên (Edge) và điện toán đám mây (Cloud). ARES giải quyết bài toán bùng nổ dung lượng dữ liệu ngữ cảnh tích lũy, tối ưu hóa khả năng thành công của quy trình dưới ràng buộc về độ trễ và năng lượng. Trong quản lý kho hàng tự động (RMFS), bài báo 52 đề xuất khung 2 giai đoạn kết hợp suy luận LLM và xác thực định hình để tối ưu hóa đồng thời việc gán đơn hàng và chọn kệ hàng (JOARS), đảm bảo 100% giải pháp đầu ra vượt qua các kiểm tra ràng buộc khắt khe. Cuối cùng, bài báo 58 giới thiệu phương pháp sử dụng LLM đóng vai trò lõi suy luận cho hệ thống truyền thông ngữ nghĩa (semantic communication) không dây mà không cần fine-tune, nhờ vào quy trình mã hóa tri thức chuyển đổi tín hiệu cảm biến và trạng thái kênh thẳng vào ngữ vựng gốc của LLM.

---

## Nguồn (5)
- [[2026-12-05_radar_G2GTS_Role-Aware_Multimodal_Ti|G2GTS: Role-Aware Multimodal Time-Series Forecasting via Sequential Factual Grounding and Predictive Guidance]] · [link](https://arxiv.org/abs/2612.05442) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Benchmarking_Deep_and_Foundati|Benchmarking Deep and Foundation Models for Agricultural Crop Price Forecasting and Market Interventions]] · [link](https://arxiv.org/abs/2612.05503) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Agentic_AI_over_Edge-Cloud_Net|Agentic AI over Edge-Cloud Networks: Task-Centric Microservice Orchestration under Communication Constraints]] · [link](https://arxiv.org/abs/2612.05769) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Two-Stage_LLM-Driven_General|A Two-Stage LLM-Driven Generalized Framework for Joint Order-Rack Optimization in RMFS]] · [link](https://arxiv.org/abs/2612.06025) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Knowledge-Base-Grounded_Fram|A Knowledge-Base-Grounded Framework for Task-Agnostic Semantic Communication via In-Context LLM Decoding]] · [link](https://arxiv.org/abs/2612.04878) · 📅 Fri, 04 Dec 2026 00:00:00 -0500