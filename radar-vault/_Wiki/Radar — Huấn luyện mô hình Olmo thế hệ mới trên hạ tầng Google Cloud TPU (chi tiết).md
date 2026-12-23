---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-12
---

# Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU]] · 2 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

**KẾT QUẢ TỔNG HỢP VÀ CẬP NHẬT TIN CÔNG NGHỆ:**

* **Hợp tác & Hạ tầng:** Viện Trí tuệ Nhân tạo Allen ([[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|Ai2]]) hợp tác với Google Cloud sử dụng hạ tầng Cloud [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]] làm phần cứng tiền huấn luyện cho thế hệ mô hình Olmo tiếp theo.
* **Lịch sử thử nghiệm:** Vào tháng 9, Google Cloud đã chứng minh năng lực khi tái hiện thành công quy trình huấn luyện mô hình Olmo 3 7B bằng framework [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|MaxText]] trên [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]], cho ra kết quả đánh giá tương đồng với bản gốc chạy trên [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|PyTorch]].
* **Thành tựu mới – Mô hình [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|Olmo 72.6B]]:** 
  * Hai bên công bố tiền huấn luyện thành công mô hình nguồn mở thế hệ tiếp theo [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|Olmo 72.6B]] với kiến trúc hỗn hợp chuyên gia (Mixture-of-Experts - MoE).
  * Mô hình sở hữu tổng cộng 72.6 tỷ tham số, nhưng chỉ kích hoạt 4.1 tỷ tham số cho mỗi token xử lý.
  * Toàn bộ quy trình được thực hiện trên một cụm duy nhất gồm 3,072 chip Cloud [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU v4]] trong thời gian 17.8 ngày, xử lý tiêu tốn 14 nghìn tỷ token dữ liệu.
* **Tối ưu hóa & Phân công vai trò:**
  * Dự án áp dụng công nghệ huấn luyện mới dựa trên phần mềm [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|MaxText]] của Google kết hợp tối ưu phần cứng (như tỷ lệ chú ý hỗn hợp 7:1), giúp cắt giảm tới 70% lượng tài nguyên tính toán so với mô hình Olmo 3 32B cũ mà vẫn đạt hiệu năng tương đương hoặc vượt trội.
  * **Ai2:** Chịu trách nhiệm cung cấp kiến trúc, tập dữ liệu Dolma và mã nguồn.
  * **Google Cloud:** Hỗ trợ hạ tầng chip [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]] và tối ưu phần cứng.
* **Cam kết mở & Lộ trình phát hành:**
  * Ai2 tái khẳng định cam kết mở toàn bộ trọng số (weights), dữ liệu huấn luyện và mã nguồn của Olmo nhằm giúp cộng đồng nghiên cứu toàn cầu có thể kiểm chứng và tái sản xuất quy trình phát triển mô hình.
  * Dự kiến toàn bộ kết quả và checkpoints sẽ được phát hành đầy đủ vào đầu năm 2027.

## Nguồn (2)
- [[2026-12-12_radar_Ai2_and_Google_Cloud_pretrain_|Ai2 and Google Cloud pretrain next Olmo 72.6B model on 3,072 TPU v4 chips]] · [link](https://digestai.news/story/ai2-and-google-cloud-pretrain-next-olmo-72-6b-model-on-3-072-tpu-v4-ch?utm_source=rss) · 📅 Thu, 10 Dec 2026 15:05:52 GMT
- [[2026-12-12_radar_Training_the_next_Olmo_with_Go|Training the next Olmo with Google Cloud TPUs]] · [link](https://huggingface.co/blog/allenai/google-cloud-neurips) · 📅 Thu, 10 Dec 2026 15:05:52 GMT