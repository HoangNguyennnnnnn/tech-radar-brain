---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-18
---

# Mô hình nền tảng vật lý và giao thức hợp nhất cho robot — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình nền tảng vật lý và giao thức hợp nhất cho robot]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Trí tuệ vật lý tổng quát đòi hỏi mô hình AI phải hiểu rõ động học và mối quan hệ nguyên nhân - kết quả trong thế giới thực. [[Radar — Mô hình nền tảng vật lý và giao thức hợp nhất cho robot|XR-Harness]] giới thiệu giao thức Robot Agent Protocol (RAP) cùng môi trường thực thi bất đồng bộ, biến cấu trúc robot thành bối cảnh có thể khám phá linh hoạt lúc runtime thay vì mã hoá cứng. XR-Harness đạt điểm trung bình 75,5 trên benchmark RoboDojo với mô hình GPT-6-Astra. Ở mảng thương mại hóa công nghiệp, TARSBOT phát triển nền tảng AI World Engine (AWE) và ký hợp tác với Aptiv để triển khai 100 robot AI vật lý dòng A-Series vào cuối năm. Các robot này đảm nhiệm 33 kịch bản ứng dụng thuộc 8 công đoạn sản xuất (như lắp ráp linh hoạt, kiểm tra phối hợp) tại nhà máy thông minh của Aptiv. Về mặt kiến trúc mô hình VLA, EffectVLA bổ sung nhiệm vụ phụ trợ dự đoán hiệu ứng hành động (action-conditioned effect prediction) trong không gian visual ẩn. Kỹ thuật này nối kết trực tiếp việc tạo hành động với hệ quả quan sát được mà không làm phát sinh chi phí tính toán khi suy luận, cải thiện rõ rệt khả năng thao tác khéo léo trên các benchmark LIBERO, LIBERO-Plus và DexJoCo.

---

## Nguồn (3)
- [[2026-12-18_radar_XR-Harness_Unified_Embodiment_|XR-Harness: Unified Embodiment Primitives for Physical Foundation Models]] · [link](https://arxiv.org/abs/2612.26417) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_How_TARSBOT_Is_Moving_Embodied|How TARSBOT Is Moving Embodied AI From Demonstrations to Factory Floors]] · [link](https://spectrum.ieee.org/tarsbot-embodied-ai-factory-robots) · 📅 Tue, 15 Dec 2026 09:00:02 +0000
- [[2026-12-18_radar_EffectVLA_Grounding_Action_Rep|EffectVLA: Grounding Action Representations through Effect Prediction]] · [link](https://arxiv.org/abs/2612.25986) · 📅 Thu, 17 Dec 2026 00:00:00 -0500