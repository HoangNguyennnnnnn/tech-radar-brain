---
type: note
source_count: 4
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-17'
---

# Tác nhân AI tự trị & Khả năng Tương tác Máy tính (Computer Use & Agentic AI) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tác nhân AI tự trị & Khả năng Tương tác Máy tính (Computer Use & Agentic AI)]] · 4 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

- **Gemini 3.5 Flash hỗ trợ Computer Use**: Google DeepMind đã đưa tính năng tương tác máy tính vào mô hình Flash chủ lực của mình. Nhà phát triển có thể dùng Gemini 3.5 Flash để xây dựng các tác nhân tùy chỉnh có khả năng nhìn, suy luận và thực hiện hành động trên các môi trường trình duyệt, di động và máy tính để bàn, tối ưu hóa cho các tác vụ tự động hóa doanh nghiệp dài hạn.
- **[[Học tăng cường]] cho CUA (Bài 40)**: Nghiên cứu (arXiv:2606.24515) giải quyết khó khăn trong việc thiết lập tín hiệu phần thưởng cho các tác nhân GUI bằng cách sử dụng VLM để đánh giá ảnh chụp màn hình kết quả. Bằng cách sửa lỗi nhiễu từ bộ đánh giá tự động trong thuật toán PPO, tỷ lệ thành công của tác nhân tăng trung bình 12,6% so với zero-shot.
- **Khung chẩn đoán lỗi SAFARI (Bài 46)**: Khi các tác nhân thực hiện các tác vụ phức tạp, chuỗi hành trình của chúng thường vượt quá giới hạn cửa sổ ngữ cảnh của LLM. SAFARI giải quyết vấn đề này bằng cách trang bị cho LLM một hộp công cụ tìm kiếm phân đoạn hành trình và bộ nhớ ngắn hạn (STM), giúp duy trì độ chính xác chẩn đoán lỗi cao hơn 20% trên tập dữ liệu Who&When.
- **Dự án OpenThoughts-Agent (Bài 54)**: Dự án OT-Agent giải quyết bài toán thiếu dữ liệu huấn luyện chuẩn cho các [[Radar — Tác nhân AI và Khả năng Giải thích Mô hình|tác nhân AI]] tổng quát. Bằng cách tinh chỉnh mô hình [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|Qwen3]]-32B trên tập dữ liệu 100K ví dụ được tuyển chọn, mô hình đạt độ chính xác trung bình 44,8% trên 7 bài kiểm tra ([[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|benchmark]]) của tác nhân, vượt qua [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]] mạnh nhất trước đó là [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]]-Terminal-32B.

## Nguồn (4)
- [[2026-06-25_radar_Computer_use_in_Gemini_35_Flas|Computer use in Gemini 3.5 Flash]] · [link](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3-5-flash/) · 📅 Wed, 24 Jun 2026 17:21:34 +0000
- [[2026-06-24_radar_Reinforcement_Learning_for_Com|Reinforcement Learning for Computer-Use Agents with Autonomous Evaluation]] · [link](https://arxiv.org/abs/2606.24515) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_SAFARI_Scaling_Long_Horizon_Ag|SAFARI: Scaling Long Horizon Agentic Fault Attribution via Active Investigation]] · [link](https://arxiv.org/abs/2606.24626) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
- [[2026-06-25_radar_OpenThoughts-Agent_Data_Recipe|OpenThoughts-Agent: Data Recipes for Agentic Models]] · [link](https://arxiv.org/abs/2606.24855) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — Google mở rộng tính năng Gemini Computer Use cho người dùng Mac miễn phí]]
- [[Radar — Meta- AI Chip, Mô hình và Tranh cãi dữ liệu]]
- [[Radar — Trí tuệ Bầy đàn và Đời sống Nhân tạo trong Không gian Mở]]
- [[Radar — Sự trỗi dậy của Tác nhân AI (AI Agents) và Đánh giá Hiệu năng]]
- [[Radar — Tin tức Công nghệ và Tài chính nổi bật khác]]
- [[Radar — Kỷ nguyên AI Agent- Sự chuyển dịch từ Chatbot sang Tác tử tự trị]]