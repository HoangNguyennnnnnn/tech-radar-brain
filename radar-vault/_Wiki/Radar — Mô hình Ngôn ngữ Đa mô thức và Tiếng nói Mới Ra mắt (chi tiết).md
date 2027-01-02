---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2027-01-02
status: draft
source_count: 8
---

# Mô hình Ngôn ngữ Đa mô thức và Tiếng nói Mới Ra mắt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình Ngôn ngữ Đa mô thức và Tiếng nói Mới Ra mắt]] · 8 nguồn · 🗓 2027-01-02

## Tổng hợp đầy đủ

Thị trường công nghệ chứng kiến đợt phát hành hàng loạt mô hình và công cụ đa dạng:

- **Mô hình quy mô lớn (Neo-Flash, Agnes 3.1 Pro)**: Arcee AI sử dụng 2.016 GPU NVIDIA GB300 trong 19 ngày để huấn luyện hai mô hình Neo-Flash (426B) và Neo-Lite (206B) sử dụng kiến trúc MoE và vòng lặp lớp. Agnes 3.1 Pro đạt điểm số ấn tượng 79,6% trên chuẩn DeepSWE 1.1 nhờ kết hợp 147B tham số LLM và 51B bảng nhúng n-gram trên RAM host.
- **Xử lý tiếng nói và Đa mô thức tương tác (MiniCPM-o 5.5, Code-vad, UniPR)**: MiniCPM-o 5.5 hỗ trợ tương tác giọng nói liên tục không bị gián đoạn khi gọi công cụ, vượt mặt Gemini 4 Live trên Omni-StreamingEval. Ngược lại, code-vad mang đến giải pháp phát hiện giọng nói siêu nhẹ chỉ 18 KiB không cần mạng Nơ-ron hay thư viện runtime. UniPR đưa ra cách biểu diễn chương trình hợp nhất để kết nối giữa việc hiểu và sinh nội dung đa phương thức.
- **Agent Tìm kiếm và Quyết định (Ajax-9B, OpenSearch-VL, Piccolo-1.5)**: Ajax-9B kết hợp Tool Router 0,8B nâng điểm BrowseComp từ 8% lên 31%. OpenSearch-VL mở bộ dữ liệu SearchVL (36k SFT / 8k RL) kèm thuật toán GRPO chống sụp đổ truy xuất. Dòng mô hình Piccolo-1.5 (4B, 9B, 27B) tiếp tục nâng cao khả năng ra quyết định đa mô thức nhờ tự cải tiến dữ liệu đệ quy (RSI).

---

## Nguồn (8)
- [[2027-01-02_radar_Compiling_Omni-Modality_via_Un|Compiling Omni-Modality via Unified Programmatic Representation]] · [link](https://arxiv.org/abs/2612.48314) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_Agnes-AIAgnes-31-Pro_model_ima|Agnes-AI/Agnes-3.1-Pro — model image-text-to-text đang nổi trên Hugging Face]] · [link](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro) · 📅 2026-12-31T09:50:00.000Z
- [[2027-01-02_radar_pewdsiepieAjax-9B_model_image-|pewdsiepie/Ajax-9B — model image-text-to-text đang nổi trên Hugging Face]] · [link](https://huggingface.co/pewdsiepie/Ajax-9B) · 📅 2026-12-29T20:47:05.000Z
- [[2027-01-02_radar_Arcee_AI_releases_Neo-Flash-Ba|Arcee AI releases Neo-Flash-Base and Neo-Lite-Base open-weight models]] · [link](https://digestai.news/story/arcee-ai-releases-neo-flash-base-and-neo-lite-base-open-weight-models?utm_source=rss) · 📅 Fri, 01 Jan 2027 21:01:04 GMT
- [[2027-01-02_radar_OpenBMBMiniCPM-o|OpenBMB/MiniCPM-o]] · [link](https://github.com/OpenBMB/MiniCPM-o)
- [[2027-01-02_radar_Researchers_introduce_code-vad|Researchers introduce code-vad for streaming voice activity detection in 18 KiB of C99]] · [link](https://digestai.news/story/researchers-introduce-code-vad-for-streaming-voice-activity-detection?utm_source=rss) · 📅 Fri, 01 Jan 2027 20:54:03 GMT
- [[2027-01-02_radar_Piccolo-15_Multimodal_Decision|Piccolo-1.5: Multimodal Decision Models through Data-Driven Recursive Self-Improvement]] · [link](https://arxiv.org/abs/2611.24651) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_OpenSearch-VL_An_Open_Recipe_f|OpenSearch-VL: An Open Recipe for Frontier Multimodal Search Agents]] · [link](https://arxiv.org/abs/2605.05185) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
