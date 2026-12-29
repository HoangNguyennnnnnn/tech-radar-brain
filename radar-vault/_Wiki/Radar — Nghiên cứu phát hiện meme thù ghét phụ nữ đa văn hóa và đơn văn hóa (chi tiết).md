---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 2
---

# Nghiên cứu phát hiện meme thù ghét phụ nữ đa văn hóa và đơn văn hóa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Nghiên cứu phát hiện meme thù ghét phụ nữ đa văn hóa và đơn văn hóa]] · 2 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Việc nhận diện các meme có nội dung thù ghét phụ nữ (misogynous memes) gặp thách thức lớn do ngữ nghĩa ẩn dụ, sự mỉa mai và phụ thuộc vào góc nhìn văn hóa của người xem. Cuộc thi ICMI 2026 Grand Challenge về Phát hiện Meme Thù ghét Phụ nữ Đa Văn hóa (CC-MMD) đã quy tụ 70 đội bóng nhằm giải quyết bài toán này trên hai nhiệm vụ: dự đoán từ góc nhìn đơn văn hóa (Task A) và dự đoán xuyên văn hóa (Task B).

Các giải pháp hàng đầu đã chứng minh tính hiệu quả của việc kết hợp đa phương thức. Đội BiasBreakers (arXiv:2612.30747v1) sử dụng mạng Graph Attention Networks (GAT) để khai phá mối quan hệ ngữ cảnh giữa hình ảnh và từ ngữ. Trong khi đó, nhóm IIT Patna (arXiv:2612.17797v1) kết hợp bộ mã hóa hình ảnh (CLIP, EfficientNet-B2) với bộ mã hóa văn bản XLM-RoBERTa thông qua cơ chế chú ý chéo hai chiều, được điều kiện hóa bởi một vector nhúng văn hóa học được (culture embedding), giúp mô hình giành chiến thắng áp đảo tại bảng xếp hạng Task A.

---

## Nguồn (2)
- [[2026-12-22_radar_BiasBreakersCC-MMD_2026_Token-|BiasBreakers@CC-MMD 2026: Token-Level Graph Reasoning for Single-Culture Misogynous Meme Detection]] · [link](https://arxiv.org/abs/2612.30747) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
- [[2026-12-15_radar_IIT_Patna_at_ICMI_2026_Grand_C|IIT Patna at "ICMI 2026 Grand Challenge on Cross-Cultural Misogynistic Meme Detection (CC-MMD)"]] · [link](https://arxiv.org/abs/2612.17797) · 📅 Mon, 14 Dec 2026 00:00:00 -0500
