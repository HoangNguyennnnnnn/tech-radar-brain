---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-09
status: draft
source_count: 3
---

# Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ chế Bộ nhớ và Chuyển giao Đa ngôn ngữ trong Mô hình Ngôn ngữ]] · 3 nguồn · 🗓 2026-12-09

## Tổng hợp đầy đủ

Khả năng lưu giữ bộ nhớ dài hạn và chuyển giao tri thức đa ngôn ngữ là hai định hướng tối ưu quan trọng cho mô hình đa phương thức. Phương pháp CarryKV chứng minh rằng trạng thái KV của các token tóm tắt có thể lưu trữ mối quan hệ thực thể mà bản thân văn bản tóm tắt không thể hiện; việc tái sử dụng cache KV giúp các câu hỏi tiếp theo truy xuất đúng thông tin lịch sử ngay cả khi câu hỏi không được biết trước lúc tạo cache. Đối với xử lý thị giác - ngôn ngữ đa ngữ, Latent Image Alignment (LIA) phát hiện ra sự suy giảm hiệu năng VQA ở các ngôn ngữ ít tài nguyên xuất phát từ sự lệch lạc biểu diễn của token ảnh trong hidden state; bằng cách can thiệp căn chỉnh hidden state này về phía các ngôn ngữ giàu tài nguyên (Anh, Trung, Nga), LIA cải thiện đáng kể khả năng phân tích ảnh. Cuối cùng, CLASP giải quyết bài toán gán nhãn cực hạn bằng cách dịch chuyển từ huấn luyện đối kháng cloze sang tự huấn luyện giả nhãn, tạo ra biểu diễn ngữ nghĩa phong phú cho không gian nhãn khổng lồ.

---

## Nguồn (3)
- [[2026-12-09_radar_Self-Guided_Unsupervised_Contr|Self-Guided Unsupervised Contrastive Learning for Extreme Zero-Shot Text Classification]] · [link](https://arxiv.org/abs/2612.12803) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Same_Text_Different_Bindings_R|Same Text, Different Bindings: Relational Memory in Contextualized KV States]] · [link](https://arxiv.org/abs/2612.12618) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
- [[2026-12-09_radar_Label-Free_Crosslingual_Alignm|Label-Free Crosslingual Alignment for Visual Question Answering]] · [link](https://arxiv.org/abs/2612.12195) · 📅 Wed, 09 Dec 2026 00:00:00 -0500
