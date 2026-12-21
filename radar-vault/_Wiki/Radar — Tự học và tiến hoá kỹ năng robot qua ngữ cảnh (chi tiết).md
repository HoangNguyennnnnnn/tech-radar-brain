---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2026-12-21
status: draft
source_count: 3
---

# Tự học và tiến hoá kỹ năng robot qua ngữ cảnh — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự học và tiến hoá kỹ năng robot qua ngữ cảnh]] · 3 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Xu hướng sử dụng các mô hình nền tảng (Foundation Models) kết hợp với các vòng lặp tự cải thiện (Self-Improvement) đang thay thế việc thu thập dữ liệu thủ công:
- **Tự tạo In-Context Learning (Self-Shot):** Tác nhân tự phân đoạn quỹ đạo chuyển động dựa trên hình ảnh trước/sau thao tác kẹp, tự xây dựng và cập nhật dữ liệu hướng dẫn (demonstrations). Khi thử nghiệm với GPT-6.2 Astra trên 42 tác vụ RoboDojo, điểm tiến độ trung bình tăng từ 40.9 lên 53.8.
- **Diễn tập hành động & Cây kỹ năng (ARISE):** Trước khi robot di chuyển, VLM kiểm tra hậu quả vật lý dựa trên truy vấn điểm 3D. Cây kỹ năng phân tầng được tinh chỉnh qua các vòng tự cải thiện ngoại tuyến (RSI), loại bỏ các lỗi thao tác không thể đảo ngược và giảm 58% dung lượng prompt so với hướng dẫn phẳng.
- **Tiến hóa từ 1 Demo (DemoEvo):** Từ 1 hướng dẫn duy nhất, agent lập trình tự điều chỉnh mã nguồn theo nhiều bố cục không gian khác nhau, kết hợp tổng hợp tri thức ngôn ngữ tự nhiên giúp nâng tỷ lệ thành công của agent trực tuyến từ 25% lên 70%.

---

## Nguồn (3)
- [[2026-12-16_radar_Self-Shot_In-Context_Learning_|Self-Shot In-Context Learning for Robot-Use Agents]] · [link](https://arxiv.org/abs/2612.20074) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
- [[2026-12-17_radar_ARISE_Rehearsing_Robot_Actions|ARISE: Rehearsing Robot Actions with a Self-Evolving Stage-Structured Skill Tree]] · [link](https://arxiv.org/abs/2612.24235) · 📅 Wed, 16 Dec 2026 00:00:00 -0500
- [[2026-12-16_radar_DemoEvo_Agentic_Evolution_beyo|DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills]] · [link](https://arxiv.org/abs/2612.19550) · 📅 Tue, 15 Dec 2026 00:00:00 -0500
