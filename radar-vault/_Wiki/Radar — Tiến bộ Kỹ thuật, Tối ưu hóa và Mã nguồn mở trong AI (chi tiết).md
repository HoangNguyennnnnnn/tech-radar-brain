---
source_count: 10
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-07-20
---

# Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI]] · 10 nguồn · 🗓 2026-07-20

## Tổng hợp đầy đủ

- **Thúc đẩy AI mã nguồn mở và bình đẳng ngôn ngữ**:
  - **[[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI|Current AI]]**: Tổ chức phi lợi nhuận do Ayah Bdeir (CEO) và Martin Tisne sáng lập, được chính phủ Pháp tài trợ 100 triệu USD cùng sự đồng hành của Quỹ Ford. Current AI đã hợp tác với bộ phận ngôn ngữ AI của chính phủ Ấn Độ (Bhashini) để phát triển [[Radar — Sự cố bảo mật AI & An ninh mạng|Suno]] Sutra - một [[Radar — Thiết bị phần cứng & Ứng dụng AI cho người dùng (Consumer AI Devices & Applicati|thiết bị phần cứng]] nhỏ gọn chạy AI ngoại tuyến hỗ trợ 22 ngôn ngữ Ấn Độ.
  - **Ollama**: Được sáng lập bởi Michael và đồng sự (những người từng phát triển Kitematic và Docker Desktop), Ollama đã trở thành nền tảng hàng đầu giúp 8,9 triệu nhà phát triển dễ dàng tải và chạy các mô hình mở cục bộ thông qua một câu lệnh duy nhất.
- **Tối ưu hóa hiệu năng phần mềm**:
  - **Claude Code và Bun**: Nhà phát triển Simon Willison phát hiện Claude Code v2.1.181+ đang sử dụng bản thử nghiệm của Bun v1.4.0 được viết lại bằng Rust, giúp cải thiện tốc độ khởi động 10% trên Linux mà không làm ảnh hưởng đến trải nghiệm người dùng.
  - **OpenAI Codex**: Một bản cập nhật metadata trên kho lưu trữ GitHub của OpenAI cho thấy kích thước cửa sổ ngữ cảnh của mô hình Codex đã bị cắt giảm từ 372k xuống còn 272k token.
- **Đột phá năng lực lập luận của mô hình thế hệ mới**:
  - **GPT-5.6**: Đạt được bước tiến lớn trong toán học khi giải quyết một khoảng cách học thuật kéo dài 30 năm trong lĩnh vực tối ưu hóa lồi (convex optimization) thông qua một câu lệnh prompt (CDC proof).
  - **Claude Fable 5**: Thể hiện sức mạnh vượt trội trong bài kiểm tra giải quyết bài toán tối ưu hóa thiết kế mạng lưới sợi quang (KIRO) - một bài toán NP-khó. Fable 5 tạo ra giải pháp tốt nhất và có tính nhất quán cực cao. Nghiên cứu cũng chỉ ra chế độ `/goal` của mô hình không phải là một công tắc vạn năng mà chỉ thay đổi vòng lặp kiểm soát và đường dẫn tìm kiếm.
- **Giải pháp phần cứng và kiến trúc mới**:
  - **SmartRAG**: Khung RAG chạy hoàn toàn trên thiết bị di động. Bằng cách kết hợp bộ nhận diện thực thể [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG|EvoNER]] và đồ thị tri thức [[Radar — Tác nhân AI và Hệ thống Tìm kiếm-RAG|MRGraph]], SmartRAG giúp một mô hình ngôn ngữ nhỏ (SLM) 1.7B đã lượng tử hóa đạt hiệu suất lập luận đa bước (multi-hop) tương đương các mô hình lớn gấp 18 lần.
  - **[[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|Hierarchical Global Attention]] ([[Radar — Tiến bộ Kỹ thuật, Tối ưu hóa và Mã nguồn mở trong AI|HGA]])**: Giải pháp kết hợp lan truyền ngược theo phân đoạn và lưu trữ KV phân tầng. HGA cho phép tinh chỉnh mô hình Qwen3-8B với ngữ cảnh lên tới 16.384 token trên card đồ họa Quadro RTX 5000 16GB VRAM (vốn thường bị lỗi tràn bộ nhớ ở mức 4.096 token), đồng thời hỗ trợ chạy suy luận lên tới 131.072 token.
  - **CoEvoT**: Khung lập luận đồ thị kết hợp giữa viết lại token văn bản sang đồ thị và hướng dẫn lập luận đồ thị sang văn bản trong một vòng lặp khép kín, giúp cải thiện hiệu suất lập luận của LLM trên dữ liệu đồ thị.
  - **Perception-RFT**: Khung đào tạo áp dụng thuật toán [[Radar — Kỹ thuật Huấn luyện, Tinh chỉnh và Tối ưu hóa LLM|GRPO]] cho tác vụ hỏi đáp tài liệu đa phương thức, bỏ qua các token lập luận trung gian để căn chỉnh trực tiếp các đặc trưng hình ảnh với đầu ra cấu trúc, giúp giảm hơn 60% chiều dài token suy luận.

---

## Nguồn (10)
- [[2026-07-20_radar_Nonprofit_Current_AI_is_racing|Nonprofit Current AI is racing to build the World Wide Web of AI, free for all]] · [link](https://techcrunch.com/2026/07/19/nonprofit-current-ai-is-racing-to-build-the-world-wide-web-of-ai-free-for-all/) · 📅 Sun, 19 Jul 2026 14:00:00 +0000
- [[2026-07-20_radar_Claude_Code_uses_Bun_written_i|Claude Code uses Bun written in Rust now]] · [link](https://simonwillison.net/2026/Jul/19/claude-code-in-bun-in-rust/) · 📅 Sun, 19 Jul 2026 10:03:23 +0000
- [[2026-07-20_radar_Ollama_All_Aboard_Open_Models|Ollama: All Aboard Open Models]] · [link](https://ollama.com/blog/all-aboard-open-models) · 📅 Sun, 19 Jul 2026 07:59:44 +0000
- [[2026-07-20_radar_OpenAI_reduces_Codex_Model_Con|OpenAI reduces Codex Model Context Size from 372k to 272k]] · [link](https://github.com/openai/codex/pull/33972/files) · 📅 Sun, 19 Jul 2026 07:54:39 +0000
- [[2026-07-18_radar_GPT-56_used_a_prompt_to_close_|GPT-5.6 used a prompt to close a 30-year gap in convex optimization]] · [link](https://old.reddit.com/r/math/comments/1uxj3cy/after_openais_cdc_proof_announcement_gpt56_used_a/) · 📅 Sat, 18 Jul 2026 13:00:52 +0000
- [[2026-07-18_radar_Fable_5_vs_GPT-56_Sol_on_an_NP|Fable 5 vs. GPT-5.6 Sol on an NP-Hard Problem: Does /goal help?]] · [link](https://charlesazam.com/blog/fable-5-gpt-5-6-sol-goal/) · 📅 Sat, 18 Jul 2026 11:00:29 +0000
- [[2026-07-18_radar_Stop_Thinking_Start_Looking_Ef|Stop Thinking, Start Looking: Efficient Post-Training for Multimodal Document Question Answering via Reasoning-Free Alignment]] · [link](https://arxiv.org/abs/2607.14682) · 📅 Sat, 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_CoEvoT_Co-Evolving_Chain-of-Th|CoEvoT: Co-Evolving Chain-of-Thought Prompting for Graph-LLM Reasoning]] · [link](https://arxiv.org/abs/2607.14114) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_SmartRAG_Native_Graph-Based_RA|SmartRAG: Native Graph-Based RAG for Mobile Device]] · [link](https://arxiv.org/abs/2607.14661) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 18 Jul 2026 00:00:00 -0400
- [[2026-07-18_radar_Long-Context_Fine-Tuning_with_|Long-Context Fine-Tuning with Limited VRAM]] · [link](https://arxiv.org/abs/2607.15105) · 📅 Sat, 18 Jul 2026 00:00:00 -0400