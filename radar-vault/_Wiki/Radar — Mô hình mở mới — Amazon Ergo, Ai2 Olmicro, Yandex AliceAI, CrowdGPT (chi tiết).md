---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: 2026-12-04
---

# Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT]] · 9 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Bốn mô hình và dự án [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]] mới công bố.

- [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|AliceAI]]-Foundation-80B-A3B-Base (Yandex): MoE 80B tham số tổng, ~3B active, huấn luyện từ đầu, Apache 2.0, kết hợp Kimi Delta Attention với full attention. [[2026-11-28_radar_AliceAI-Foundation-80B-A3B-Bas|nguồn]]
- [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|Amazon Ergo]]: mô hình suy luận agentic open-weights, tối ưu cho agent doanh nghiệp và phát triển phần mềm, nhắm tốc độ cao và chi phí thấp. [[2026-12-02_radar_Amazon_Ergo_A_fast_cost-effect|nguồn]]
- CrowdGPT: dự án AI huấn luyện cộng tác, không cần trung tâm dữ liệu — người dùng chạy app trên máy cá nhân để góp GPU cho mô hình. [[2026-12-01_radar_CrowdGPT_A_Collaboratively_Tra|nguồn]]
- [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|Ai2]] [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|Olmicro]]: 5 [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] mở hoàn toàn 275M–2,7B tham số, kiến trúc lai, phục vụ nghiên cứu và thử nghiệm. [[2026-12-01_radar_Introducing_Olmicro_Small_effi|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 tin (3/12): ba mô hình mở mới, một mô hình vật lý chuyên ngành và một phân tích khoảng cách giữa mô hình mở và mô hình đóng.

- MiniMax-M4: mô hình mở đa phương thức MoE 2,74 nghìn tỉ tham số, 66 tỉ tham số hoạt động mỗi token, ngữ cảnh 1 triệu token; đẩy KV cache xuống SSD (MSA2, MFlashKV); trọng số 'sẽ phát hành sớm' [[2026-12-03_radar_MiniMax-M4_an_open-weight_nati|nguồn]]
- Prelude 9B: mô hình đầu tiên của liên minh OpenEuroLLM, công khai cả dữ liệu, code, log huấn luyện theo Apache 2.0; khoảng 10 nghìn tỉ token, 35 ngôn ngữ, huấn luyện trên siêu máy tính Leonardo (1.024 GPU); bản instruct chưa ra [[2026-12-03_radar_Prelude_9B_open_European_model|nguồn]]
- Molmo 3 (Ai2): VLM mở cả trọng số, dữ liệu, code, hiểu hình học 3D — ước lượng khoảng cách, hướng bề mặt, nhận cùng một điểm qua nhiều góc nhìn kể cả khi bị che [[2026-12-03_radar_Molmo_3_Bringing_3D_understand|nguồn]]
- [[Radar — Mô hình AI và Tối ưu hóa hiệu năng|Mistral]] [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|Crashtral]]: [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]] vật lý đầu tiên của [[Radar — Mô hình AI và Tối ưu hóa hiệu năng|Mistral]], dự đoán trong vài giây thân xe biến dạng khi đâm trực diện, dùng cho nhiều mẫu xe; bản xem trước, trọng số mở dự kiến tháng 1/2027 [[2026-12-03_radar_Mistral_Crash_Dynamics_aka_Cra|nguồn]]
- Raschka đo độ trễ của mô hình mở theo Artificial [[Radar — Công cụ và Nền tảng Nghiên cứu & Phân tích|Analysis]] Progress Index: ngày 3/12 [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|Kimi K3.1 Pro]] (337) ngang mức Claude Fable 5.1 đạt 93 ngày trước; [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|Amazon Ergo]] (323) chậm 177 ngày; Claude Fable 5.2 dẫn đầu với 368 [[2026-12-03_radar_How_Far_Behind_Are_Open-Weight|nguồn]]

## Nguồn (9)
- [[2026-12-03_radar_MiniMax-M4_an_open-weight_nati|MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts (MoE) model]] · [link](https://github.com/MiniMax-AI/MiniMax-M4) · 📅 Thu, 03 Dec 2026 15:52:34 +0000
- [[2026-12-03_radar_Prelude_9B_open_European_model|Prelude 9B open European model]] · [link](https://openeurollm.eu/blog/prelude-announcement) · 📅 Thu, 03 Dec 2026 17:32:51 +0000
- [[2026-12-03_radar_Molmo_3_Bringing_3D_understand|Molmo 3: Bringing 3D understanding and grounding to an open vision-language model]] · [link](https://huggingface.co/blog/allenai/molmo3) · 📅 Thu, 03 Dec 2026 15:55:32 GMT
- [[2026-12-03_radar_Mistral_Crash_Dynamics_aka_Cra|Mistral Crash Dynamics, aka Crashtral]] · [link](https://mistral.ai/news/mistral-crash-dynamics/) · 📅 Thu, 03 Dec 2026 14:02:25 +0000
- [[2026-12-03_radar_How_Far_Behind_Are_Open-Weight|How Far Behind Are Open-Weight Models?]] · [link](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) · 📅 Thu, 03 Dec 2026 16:22:57 +0000
- [[2026-11-28_radar_AliceAI-Foundation-80B-A3B-Bas|AliceAI-Foundation-80B-A3B-Base]] · [link](https://arxiv.org/abs/2611.34529) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-12-02_radar_Amazon_Ergo_A_fast_cost-effect|Amazon Ergo: A fast, cost-effective open-weights model]] · [link](https://www.aboutamazon.com/amazon-ergo) · 📅 Tue, 01 Dec 2026 17:52:30 +0000
- [[2026-12-01_radar_CrowdGPT_A_Collaboratively_Tra|CrowdGPT – A Collaboratively Trained AI]] · [link](https://www.crowdgpt.net/) · 📅 Mon, 30 Nov 2026 19:48:01 +0000
- [[2026-12-01_radar_Introducing_Olmicro_Small_effi|Introducing Olmicro: Small, efficient hybrid models built in the open]] · [link](https://huggingface.co/blog/allenai/olmicro) · 📅 Mon, 30 Nov 2026 16:17:39 GMT