---
type: note
tags: [type/radar, domain/tech, radar-kind/xu-hướng, radar-detail]
updated: 2027-01-01
status: draft
source_count: 6
---

# Xu hướng và Sự Phát triển của Hệ sinh thái Mô hình Mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xu hướng và Sự Phát triển của Hệ sinh thái Mô hình Mở]] · 6 nguồn · 🗓 2027-01-01

## Tổng hợp đầy đủ

Năm 2026 chứng kiến sự bùng nổ của các mô hình open-weight với 98 bản phát hành trọng yếu. Mặc dù các mô hình thương mại vẫn dẫn trước khoảng 3–6 tháng trên các bảng xếp hạng như Artificial Analysis Progress Index, thế giới mã nguồn mở vẫn đạt nhiều tiến bộ kiến trúc quan trọng. 

Ant Group phát hành LLaDA3.0-Air-Preview (125B tham số, kích hoạt 5.5B mỗi token) dưới giấy phép MIT. Mô hình kết hợp dự đoán token tiếp theo và khôi phục khối token bị che (block diffusion), dùng cơ chế Self-Spec để tự kiểm tra các token dự phóng trong 1 pass, tăng 3.27 lần tốc độ giải mã end-to-end. Agnes 3.1 Flash (42B tham số, kích hoạt 4.4B) tích hợp bảng nhúng n-gram 20B chạy trên RAM host, hỗ trợ ngữ cảnh 1 triệu token. 

Ngoài ra, SingVL-S1 (4B và 27B) tối ưu hóa các bài toán ra quyết định thị giác - văn bản thành dự đoán single-token, hỗ trợ cơ chế thực thi song song RI-Mask. GeoExperts phân chia địa cầu thành các vùng và huấn luyện các chuyên gia LoRA riêng biệt để chuyển đổi địa chỉ tự nhiên thành tọa độ địa lý mà không cần dữ liệu tra cứu ngoài tại thời điểm chạy. Cuối cùng, nghiên cứu huấn luyện mô hình khoa học 291M với chi phí $30 cho thấy tính khả thi của việc tạo LLM chuyên biệt với ngân sách tối thiểu.

---

## Nguồn (6)
- [[2027-01-01_radar_Agnes-AIAgnes-31-Flash_model_i|Agnes-AI/Agnes-3.1-Flash — model image-text-to-text đang nổi trên Hugging Face]] · [link](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash) · 📅 2026-12-31T09:49:16.000Z
- [[2027-01-01_radar_GeoExperts_Scaling_Global_Geoc|GeoExperts: Scaling Global Geocoding with Region-Aware LoRA Experts]] · [link](https://arxiv.org/abs/2612.41775) · 📅 2026-12-30T00:00:00.000Z
- [[2027-01-01_radar_SingVL-S1_Unified_Multimodal_D|SingVL-S1: Unified Multimodal Decision Models with Efficient Shared-Prefix Parallel Inference]] · [link](https://arxiv.org/abs/2612.47735) · 📅 Thu, 31 Dec 2026 00:00:00 -0500
- [[2027-01-01_radar_Open-weight_LLM_releases_hit_9|Open-weight LLM releases hit 98 in 2026]] · [link](https://digestai.news/story/open-weight-llm-releases-hit-98-in-2026?utm_source=rss) · 📅 Thu, 31 Dec 2026 12:06:14 GMT
- [[2027-01-01_radar_Science_LLM_pretraining_hits_0|Science LLM pretraining hits 0.864 bits per byte, report says]] · [link](https://digestai.news/story/science-llm-pretraining-hits-0-864-bits-per-byte-report-says?utm_source=rss) · 📅 Thu, 31 Dec 2026 12:00:00 GMT
- [[2027-01-01_radar_Ant_Group_opens_LLaDA30-Air-Pr|Ant Group opens LLaDA3.0-Air-Preview weights under MIT]] · [link](https://www.aiaffairs.com/technology/ant-group-llada3-air-preview-open-weights-mit/) · 📅 Thu, 31 Dec 2026 04:05:55 +0000
