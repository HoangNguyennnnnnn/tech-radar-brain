---
type: note
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
updated: '2026-12-27'
---

# Mô hình tìm kiếm dữ liệu y tế bảo mật của Google DeepMind — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình tìm kiếm dữ liệu y tế bảo mật của Google DeepMind]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Google DeepMind đã công bố mô hình AI nhúng (embedding model) cục bộ phục vụ các nhà phát triển và cơ sở y tế. Được phát triển dựa trên nền tảng EmbeddingGemma 2, mô hình này có khả năng mã hóa hình ảnh y khoa, văn bản lâm sàng và dữ liệu di truyền đơn bào (single-cell data) thành chuỗi vectơ 768 chiều. Nhờ đó, hệ thống cho phép tìm kiếm dữ liệu có liên quan chéo giữa ba dạng dữ liệu này ngay trên thiết bị mà không làm rò rỉ hồ sơ bệnh nhân ra khỏi mạng nội bộ của tổ chức.

Mô hình hiện được phát hành trên các nền tảng [[Hugging Face]], Gemini và Kaggle dưới điều khoản sử dụng HAI-DEF, với các phiên bản nén có dung lượng nhỏ hơn 200 MB. Tổ chức Crane AI Labs tại Uganda đang ứng dụng mô hình này để xây dựng hệ thống tra cứu ngoại tuyến cho nhân viên y tế tuyến đầu. Theo báo cáo kỹ thuật từ Google, mô hình đã vượt qua các chỉ số cơ sở trên 32/33 bài kiểm tra sinh y chuẩn. Khi kết hợp với mô hình MedGemma 2, hệ thống đạt độ chính xác 95% trong bài thử nghiệm trả lời câu hỏi dựa trên 5 hồ sơ y tế mô phỏng được truy xuất.

---

## Nguồn (1)
- [[2026-12-18_radar_Google_DeepMind_releases_local|Google DeepMind releases local search model for private medical data]] · [link](https://www.aiaffairs.com/technology/google-deepmind-embeddinggemma-biomedicine-search/) · 📅 Thu, 17 Dec 2026 19:30:56 +0000

## Liên quan
- [[Radar — Mô hình AI và bộ dữ liệu chuyên biệt cho Y tế, Sinh học và AAC]]
- [[Radar — Phát triển & Tối ưu hóa mô hình AI]]