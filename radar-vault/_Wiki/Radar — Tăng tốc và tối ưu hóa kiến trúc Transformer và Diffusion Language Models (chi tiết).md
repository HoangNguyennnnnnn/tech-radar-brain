---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models]] · 2 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Hai nghiên cứu tập trung tối ưu hiệu năng tính toán và dung lượng tham số trên các kiến trúc hiện đại:
- **B3 (Bài 2):** Khắc phục điểm yếu chậm trễ theo khối (block boundary latency) trong [[Radar — Tăng tốc và tối ưu hóa kiến trúc Transformer và Diffusion Language Models|Diffusion Language Models]] (DLMs). B3 cho phép hai khối token tự hiệu chỉnh và tinh chỉnh song song, giúp đẩy mạnh ranh giới tối ưu Pareto giữa độ trễ và chất lượng sinh dữ liệu trên 10 tập dữ liệu thử nghiệm.
- **BiLoopFormer (Bài 3):** Khai thác tính đối xứng của cơ chế tự chú ý (self-attention) bằng cách chạy khối Transformer dùng chung theo cả hai chiều ngược và xuôi với hai loại mặt nạ (prefix/suffix mask) khác nhau. Kết quả tạo ra bộ mã hóa hình ảnh cực kỳ tiết kiệm tham số, đạt hiệu quả cao trên các bài toán phân đoạn ảnh y tế (polyp segmentation, MedMNIST) và [[Radar — Khôi phục ảnh và video — all-in-one, siêu phân giải, phơi sáng, thiếu sáng|khôi phục ảnh]] dưới nước.

---

## Nguồn (2)
- [[2026-12-04_radar_Blurring_the_Block_Boundaries_|Blurring the Block Boundaries: Overlapping Block Denoising for Efficient Diffusion Language Models]] · [link](https://arxiv.org/abs/2611.14387) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_BiLoopFormer_Reusing_a_Shared_|BiLoopFormer: Reusing a Shared Transformer Stack Forward and Backward for Vision]] · [link](https://arxiv.org/abs/2612.03102) · 📅 Thu, 03 Dec 2026 00:00:00 -0500