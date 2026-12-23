---
aliases:
- Aurora
- Aurora 1.5
- Microsoft Aurora
source_count: 1
sources:
- 2026-12-07_Aurora_15_Extending_open_foundation_mode
status: draft
summary: 'Mô hình nền mở của Microsoft dự báo thời tiết/khí quyển: 26 biến, theo giờ,
  dự báo tổ hợp xác suất; hơn ECMWF ENS ở 88,9% mục tiêu'
tags:
- type/entity
type: entity
updated: '2026-12-07'
---

# Aurora 1.5 (mô hình nền hệ Trái Đất của Microsoft)

**Aurora** là mô hình nền (foundation model) cho hệ Trái Đất của Microsoft Research AI for Science, ra mắt 2024, đăng Nature 2025. Một mô hình duy nhất được thích nghi cho thời tiết tầm trung, sóng biển, hoá học khí quyển và các ứng dụng khí hậu, kể cả dự báo phân giải cao qua fine-tune [2026-12-07 Aurora 15 Extending open foundation mode](https://microsoft.com/en-us/research/blog/aurora-1-5-extending-open-foundation-models-for-weather-and-earth-system-applications).

## Aurora 1.5 có gì mới
- Thêm **22 biến** (từ 4 lên 26): bề mặt, mực áp suất, gió, nhiệt độ, độ ẩm, mưa, bức xạ, mây.
- **Độ phân giải thời gian theo giờ**: cho thời điểm bắt đầu mưa, quyết định giao dịch, bão đổ bộ.
- **Dự báo tổ hợp xác suất (ensemble)**: nhiễu ngẫu nhiên có kiểm soát đưa vào đường conditioning tiềm ẩn → nhiều phương án dự báo để ước lượng độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]]. Huấn luyện qua [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] nhiều giai đoạn, cuối cùng [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] tự hồi quy trên dữ liệu ECMWF HRES 2018–2023.

## Kết quả
- Hơn ensemble vật lý ECMWF ENS ở **88,9%** mục tiêu (biến × tầm dự báo) được đánh giá.
- Bão nhiệt đới 2024–2025: sai số quỹ đạo giảm khoảng **1/3** (trung vị ensemble, ngày 5) so với Aurora gốc; ví dụ bão Helene.

## Ứng dụng đang có
- **Năng lượng**: BKW dùng Aurora 1.5 cho vận hành năng lượng phụ thuộc thời tiết (tái tạo).
- **Hấp thụ carbon**: Terradot / TerraNova dùng biểu diễn thời tiết từ Aurora để ước lượng CO₂ hấp thụ bằng phong hoá đá tăng cường.
- **Khí hậu**: thử nghiệm cùng UK Met Office.
- Ngành mục tiêu: năng lượng, nông nghiệp, [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]], [[Radar — Quản trị và an toàn AI|rủi ro]] [[Radar — Tác động môi trường và năng lượng từ các trung tâm dữ liệu AI|khí hậu]].

## Phát hành
- Mã mở trên GitHub, checkpoint trên [[Hugging Face]]; có trên Microsoft Foundry; kèm Agent Skills để thích nghi Aurora cho ứng dụng mới. Dùng thương mại: liên hệ Microsoft.

## Lưu ý từ nguồn
- Mô hình nền nên **bổ trợ, không thay thế** mô hình vật lý và chuyên môn ngành.

## Liên quan
- [[Radar — AI cho năng lượng, khí hậu và ô nhiễm — toà nhà, carbon, phát thải, thời tiết]]