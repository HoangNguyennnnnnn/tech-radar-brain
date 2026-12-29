---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-29'
---

# Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

[[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số|Reflection AI]] công bố hoàn thành giai đoạn tiền huấn luyện cho mô hình [[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số|Beam 2]] — một mô hình MoE kích thước cực lớn với tổng cộng 839 tỷ tham số, trong đó 39 tỷ tham số được kích hoạt cho mỗi luồng tính toán. Kết quả thử nghiệm ghi nhận chỉ số validation loss đạt 0.3823 bits/byte, thể hiện mức cải thiện hiệu suất tính toán gấp 2.03 lần so với mô hình Beam Base.

Về mặt kỹ thuật, [[Radar — Reflection AI hoàn thành tiền huấn luyện mô hình Beam 2 với 839 tỷ tham số|Beam 2]] tái cấu trúc hạ tầng mô hình bằng cách chia luồng dư thành 4 dòng song song, đồng thời chuyển đổi thuật toán tối ưu từ AdamC sang MuonH, cho phép mở rộng kích thước batch size từ 50 triệu lên 134 triệu token. Đáng chú ý, hiệu suất vận hành hệ thống phần cứng (goodput) trên các cụm máy chủ NVIDIA GB300 của công ty đã tăng từ 76.9% lên 92.4%. Sự cải thiện này có đóng góp lớn từ một agent tự quản lý hạ tầng, giúp tự động chẩn đoán và khắc phục 160/195 sự cố dừng đột ngột do lỗi phần cứng.

---

## Nguồn (1)
- [[2026-12-10_radar_Reflection_AI_completes_pretra|Reflection AI completes pretraining for 839B-parameter Beam 2]] · [link](https://digestai.news/story/reflection-ai-completes-pretraining-for-839b-parameter-beam-2?utm_source=rss) · 📅 Mon, 07 Dec 2026 21:05:02 GMT

## Liên quan
- [[Radar — Reflection AI ra mắt thông số và tối ưu hóa hạ tầng cho Beam 1.0]]