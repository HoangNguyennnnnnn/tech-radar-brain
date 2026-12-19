---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-17
---

# Mô hình Transformer siêu nhỏ LoomNano 1.1 — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Transformer siêu nhỏ LoomNano 1.1]] · 1 nguồn · 🗓 2026-12-17

## Tổng hợp đầy đủ

Dự án [[Radar — Mô hình Transformer siêu nhỏ LoomNano 1.1|LoomNano]] công bố phiên bản 1.1 mang đến ba mô hình [[Radar — Lý thuyết, Tiền huấn luyện & Cơ chế Hoạt động của LLM|Transformer]] kích thước cực nhỏ dành cho mục đích nghiên cứu và huấn luyện từ đầu. Trong đó, mô hình [[Radar — Mô hình Transformer siêu nhỏ LoomNano 1.1|LoomNano]]-100K chuyên trách tác vụ xử lý số học đã đạt điểm số tuyệt đối, hoàn thành chính xác toàn bộ 114.597 prompt thử nghiệm liên quan đến sắp xếp chữ số.

Hai mô hình xử lý văn bản còn lại được kiểm thử khả năng dự đoán trên tập dữ liệu gồm 53.030 ký tự trích từ truyện Sherlock Holmes và WikiText-2. Các mô hình này được xây dựng trên cấu trúc lớp tiêu chuẩn của Llama, lưu trữ trọng số ở định dạng FP32 và tương thích trực tiếp với thư viện [[Hugging Face]] Transformers. Đáng chú ý, toàn bộ quá trình huấn luyện các mô hình này chỉ cần sử dụng một card đồ họa phổ thông duy nhất là NVIDIA RTX 3060 Ti.

---

## Nguồn (1)
- [[2026-12-17_radar_LoomNano_releases_three_tiny_t|LoomNano releases three tiny transformers for training from scratch]] · [link](https://digestai.news/story/loomnano-releases-three-tiny-transformers-for-training-from-scratch?utm_source=rss) · 📅 Wed, 16 Dec 2026 17:40:07 GMT