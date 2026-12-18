---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-18'
status: draft
source_count: 3
---

# Tự cải thiện, sửa lỗi mã nguồn và học từ thất bại của Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự cải thiện, sửa lỗi mã nguồn và học từ thất bại của Agent]] · 3 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Khả năng tự sửa lỗi và tự cải thiện đóng vai trò then chốt để agent vận hành độc lập. Trong môi trường công nghiệp với phản hồi nhiễu, RoVeRSI áp dụng cơ chế xác minh cuốn chiếu (rolling-verified): đề xuất thay đổi dựa trên phản hồi hiện tại nhưng đánh giá hiệu quả trên các tác vụ tiếp theo chưa từng gặp, tránh việc agent học lặp lại các lỗi có sẵn trong dữ liệu phản hồi. Đối với mảng sửa mã nguồn (code repair), framework RtR tận dụng bản chất của mô hình masked diffusion language models (DLM) để khôi phục và điền đoạn mã bị lỗi theo chiến lược "sửa trước, viết lại sau" (edit-first), rút ngắn thời gian sửa từ 14,9 giây xuống 5,7 giây mỗi lỗi khi kết hợp với Qwen2.5-Coder. Với các agent hoạt động tương tác dài hạn, PinPatch thay thế việc tự chẩn đoán bằng lời nói (vốn rất kém trên mô hình nhỏ) bằng các đầu dò (probes) trên trạng thái ẩn của mô hình được giám sát bởi kết quả tập phim, chặn đứng các hành động dẫn đến thất bại và phân bổ điểm thưởng chính xác cho từng bước thực thi.

---

## Nguồn (3)
- [[2026-12-18_radar_RoVeRSI_Rolling-Verified_Recur|RoVeRSI: Rolling-Verified Recursive Self-Improvement from Noisy Feedback in Batched Data Streams]] · [link](https://arxiv.org/abs/2612.25282) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Remask_to_Repair_Efficient_Tes|Remask to Repair: Efficient Test-Gated Edit-First Code Repair for Diffusion and Autoregressive Models]] · [link](https://arxiv.org/abs/2612.26721) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_PinPatch_Self-Evolving_Agent_P|PinPatch: Self-Evolving Agent Procedures that Learn from Failure without Self-Diagnosis]] · [link](https://arxiv.org/abs/2612.25716) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tự cải tiến Khứ hồi cho Agent AI (Agent RSI)]]