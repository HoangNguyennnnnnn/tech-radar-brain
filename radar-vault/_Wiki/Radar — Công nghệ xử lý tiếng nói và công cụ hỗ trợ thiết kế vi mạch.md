---
aliases:
- Phonon TTS
- TranscribePsy2
- LePallas
- CEPlace
- Graph Agent
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
type: note
updated: '2026-12-12'
---

# Công nghệ xử lý tiếng nói và công cụ hỗ trợ thiết kế vi mạch

> 📄 Thông tin · 5 nguồn · 🗓 🆕 Mới 2026-12-12

## Điểm chính

- [[Hugging Face]] phát hành Phonon TTS hỗ trợ 15 ngôn ngữ, kích thước ~40M tham số, chạy trực tiếp trên thiết bị bằng CPU.
- Tether AI ra mắt TranscribePsy2 (phiên bản 0.6B và 250M) đạt độ chính xác nhận dạng giọng nói vượt Parakeet của NVIDIA.
- Khung LePallas ứng dụng thuật toán Lean 4 để kiểm định hình thức ([[Radar — LLM và agent trong thiết kế, kiểm chứng phần cứng|formal verification]]) các nhân [[Radar — Huấn luyện mô hình Olmo thế hệ mới trên hạ tầng Google Cloud TPU|TPU]] Pallas.
- CEPlace đề xuất phương pháp tối ưu bố trí vi mạch (placement) không trơn giải quyết bài toán HPWL và mật độ ô.
- Trợ lý Graph-grounded LLM Agent tự động khởi tạo môi trường kiểm thử (testbench) cho mạch tương tự (analog circuits).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Công nghệ xử lý tiếng nói và công cụ hỗ trợ thiết kế vi mạch (chi tiết)|Công nghệ xử lý tiếng nói và công cụ hỗ trợ thiết kế vi mạch — chi tiết]]

## Nguồn (5)
- [[2026-12-10_radar_Graph-grounded_LLM_Agent_for_S|Graph-grounded LLM Agent for Self-evolving Analog Testbench Generation]] · [link](https://arxiv.org/abs/2612.14480) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_CEPlace_Nonsmooth_Global_Place|CEPlace: Nonsmooth Global Placement via Collapse-Expand Alternation]] · [link](https://arxiv.org/abs/2612.14236) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-10_radar_LePallas_Lean-Assisted_Formal_|LePallas: Lean-Assisted Formal Verification of TPU Pallas Kernels]] · [link](https://arxiv.org/abs/2612.14168) · 📅 Thu, 10 Dec 2026 00:00:00 -0500
- [[2026-12-12_radar_Hugging_Face_releases_Phonon_T|Hugging Face releases Phonon TTS in 15 languages]] · [link](https://digestai.news/story/hugging-face-releases-phonon-tts-in-15-languages?utm_source=rss) · 📅 Thu, 10 Dec 2026 00:00:00 GMT
- [[2026-12-10_radar_QVAC_TranscribePsy2_More_Accur|QVAC TranscribePsy2: More Accurate Multilingual Speech Recognition, from Phone to GPU]] · [link](https://huggingface.co/blog/qvac/transcribepsy2) · 📅 Thu, 10 Dec 2026 09:18:08 GMT

## Liên quan
- [[Radar — Trợ lý giọng nói và Biên dịch cuộc họp cục bộ]]
- [[Radar — Công cụ đa phương tiện, Trợ lý giọng nói và Tìm kiếm AI]]
- [[Radar — Mô hình Hoá Giọng nói, Xử lý Âm thanh và Hiệu chỉnh Chuỗi Văn bản Trực tiếp]]