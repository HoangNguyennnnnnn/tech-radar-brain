---
type: text-capture
created: 2026-12-14
tags:
- type/text-capture
status: draft
confidence: low
source: text:ad5a5c5cb988c59c
wiki_status: ingested
ingested_at: '2026-12-14'
ingested_hash: 6774ae735a94debac91f75197a06c7b3f4ab2a20
---

# PVRF — All-in-one Adverse Weather Removal via Prior-modulated and Velocity-constrained Rectified Flow (NeurIPS 2026)

# All-in-one Adverse Weather Removal via Prior-modulated and Velocity-constrained Rectified Flow (PVRF)

- Venue: NeurIPS 2026 poster
- Authors: Wei Dong, Han Zhou, Terry Ji, Guanhua Zhao, Shahab Asoodeh, Yulun Zhang, Guangtao Zhai, Jun Chen, Xiaohong Liu
- OpenReview: https://openreview.net/forum?id=t5syQ7vPjU
- PDF: https://openreview.net/pdf/447b91e1d76165569698b04dc0342157af45a2b0.pdf
- Ghi chú: tóm tắt lại từ bản tóm lược Lacuna Research (https://lacuna.tiptreesystems.com/work/all-in-one-adverse-weather-removal-via-prior), chưa đọc toàn văn PDF.

## Ghi chú tóm lược (diễn đạt lại)
- Bài toán: một mạng duy nhất khôi phục ảnh bị mọi loại thời tiết xấu (mưa, tuyết, sương mù, thiếu sáng, mờ), kể cả khi trộn lẫn nhiều loại.
- Hai trở ngại: (1) phân loại thời tiết bằng nhãn one-hot vỡ khi suy giảm trộn lẫn hoặc lạ; (2) đánh đổi perception–distortion: tối ưu sai số pixel → ảnh mịn mờ; diffusion → sắc nét nhưng bịa chi tiết.
- Phương pháp hai giai đoạn:
  - AWR-QA (zero-shot): hỏi VLM đóng băng câu hỏi Có/Không kèm định nghĩa ngắn ("ảnh có sương mù không?"), lấy logit token làm vector xác suất mềm cho loại thời tiết; hỏi thêm mức visibility, contrast, sharpness (tốt → kém).
  - Giai đoạn 1 — anchor độ trung thực cao: tiêm cảm nhận VLM vào backbone AdaIR qua 2 khối cắm thêm: AMN (Attribute-Modulated Normalization, scale/shift theo điểm thuộc tính) và WWA (Weather-Weighted Adapter, nhánh conv cho mỗi loại thời tiết, trộn theo xác suất mềm).
  - Giai đoạn 2 — rectified flow trong không gian residual: nhiễu Gaussian thích nghi theo độ khó ảnh (δ ∈ [0.025, 0.1]) tính từ độ bất định/độ nặng của VLM; đầu ra mạng nhân với t(1−t) để bảo đảm tại t=1 dòng chảy rơi đúng đích (terminal consistency) theo cấu trúc. Cải tiến trên PMRF (Posterior-Mean Rectified Flow).
- Dữ liệu: Setting I (3 tác vụ: Reside-6K, Rain100H, Snow100K-L); Setting II (+ LOLv2-Real); Setting III (5 tác vụ: GoPro, LOL, Snow100K-L, mưa gộp, Reside-6K). Tổng quát hoá zero-shot: HIDE, MEF, NPE, DICM, RealRain-1k, thiếu sáng+mờ, CDD-11 (suy giảm kết hợp thực như thiếu sáng + sương + mưa).
- Kết quả: Setting I PSNR trung bình 30,33 dB vs AdaIR 29,19 dB (+1,14 dB); FID 14,37 → 10,18. Thắng cả 5 tác vụ Setting III trên PSNR, SSIM, LPIPS. CDD-11 thiếu sáng + sương: MUSIQ 52,65 vs Histoformer 44,51. Ablation: chỉ tăng tham số AdaIR 29,19 → 29,49 dB; thêm AMN+WWA → 30,52 dB; giai đoạn 2 từ PMRF thường 28,27 dB → 30,33 dB.
- Hạn chế: paper không bàn; bản tóm lược lưu ý chưa nói chi phí gọi VLM lúc suy luận.