---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở]] · 5 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Năm tin về lớp trung gian giữa ứng dụng/agent và mô hình.

- Coral (Show HN): gateway tự host đứng giữa agent và hệ thống — agent gọi tool bằng chương trình TypeScript ngắn, lưu thành tool tái dùng và chia sẻ cho cả nhóm agent. [[2026-11-21_radar_Show_HN_Coral_Open-source_gate|nguồn]]
- [[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở|GoModel]] (Show HN): AI gateway mã nguồn mở thay LiteLLM — sau ra mắt 4/2026 đạt 145K+ lượt docker pull, 45+ người đóng góp; một số công ty chuyển từ LiteLLM/OmniRoute sang. [[2026-12-02_radar_Show_HN_GoModel_an_open-source|nguồn]]
- [[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở|Hetzner]] [[Radar — Chip AI Jalapeño của OpenAI|Inference]] API: suy luận mô hình [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] tương thích OpenAI, giá minh bạch, không lưu dữ liệu (zero data retention). [[2026-12-01_radar_Hetzner_Inference_API|nguồn]]
- Moat: dịch vụ thay [[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở|OpenRouter]] dạng hội viên 5 USD/tháng, truy cập mô hình chất lượng cao giá bán buôn, không giới hạn theo giờ/tuần/tháng. [[2026-11-27_radar_Moat_OpenRouter_replacement|nguồn]]
- [[Hugging Face]] hợp tác [[Radar — Gateway và dịch vụ suy luận LLM giá rẻ, mã nguồn mở|OpenRouter]] để chạy mô hình [[Radar — Mô hình mở mới — Amazon Ergo, Ai2 Olmicro, Yandex AliceAI, CrowdGPT|open-weight]] dễ hơn. [[2026-11-21_radar_Hugging_Face_and_OpenRouter_jo|nguồn]]

## Nguồn (5)
- [[2026-11-21_radar_Show_HN_Coral_Open-source_gate|Show HN: Coral – Open-source gateway where agents write their own tools]] · [link](https://github.com/withcoral/coral) · 📅 Mon, 16 Nov 2026 14:14:51 +0000
- [[2026-12-02_radar_Show_HN_GoModel_an_open-source|Show HN: GoModel – an open-source AI gateway – LiteLLM alternative]] · [link](https://gomodel.enterpilot.io/) · 📅 Tue, 01 Dec 2026 14:24:52 +0000
- [[2026-12-01_radar_Hetzner_Inference_API|Hetzner Inference API]] · [link](https://www.hetzner.com/ai/inference-api/) · 📅 Tue, 01 Dec 2026 08:51:47 +0000
- [[2026-11-27_radar_Moat_OpenRouter_replacement|Moat: OpenRouter replacement]] · [link](https://commandcode.ai/moat) · 📅 Thu, 26 Nov 2026 06:32:48 +0000
- [[2026-11-21_radar_Hugging_Face_and_OpenRouter_jo|Hugging Face and OpenRouter join forces to make open-weight models easy to run]] · [link](https://huggingface.co/blog/openrouter) · 📅 Mon, 16 Nov 2026 00:00:00 GMT