---
source_count: 8
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: '2026-07-28'
---

# Phát triển Mô hình AI nguồn mở & Công cụ Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phát triển Mô hình AI nguồn mở & Công cụ Agent]] · 8 nguồn · 🗓 2026-07-17

## Tổng hợp đầy đủ

- **[[Radar — Quản trị và an toàn AI|Rủi ro]] đầu độc [[Radar — Tranh cãi chính sách kiểm soát mô hình AI nguồn mở tại Mỹ|mô hình nguồn mở]]**: Katie Paxton-Fear (giảng viên an ninh mạng tại Đại học Manchester Metropolitan) đã chứng minh chuỗi cung ứng AI nguồn mở rất dễ bị tổn thương khi cài đặt thành công [[Radar — Backdoor, watermark và truy nguồn nội dung do AI tạo|backdoor]] vào mô hình chỉ với dưới 100 USD và 10 ví dụ huấn luyện. Mô hình càng lớn thì càng dễ bị đầu độc, cho phép kích hoạt thực thi mã từ xa (RCE).
- **LM Studio Bionic**: Công cụ [[AI Agent]] mới được thiết kế để làm việc với các mô hình nguồn mở (chạy cục bộ hoặc trên đám mây bảo mật). Bionic cam kết không lưu trữ dữ liệu và không huấn luyện trên dữ liệu người dùng. Công cụ tích hợp tính năng nhập liệu bằng giọng nói ngoại tuyến sử dụng mô hình Voxtral của [[Radar — Mistral ra mắt AI Agent -Vibe- tối ưu cho mã nguồn quy mô lớn|Mistral AI]].
- **[[NVIDIA]] [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]] 3 Embed**: Bộ mô hình nhúng mã nguồn mở và thương mại được thiết kế để cải thiện chất lượng truy xuất cho hệ thống RAG và agentic retrieval. Phiên bản [[Radar — Agent điều khiển máy tính, web và điện thoại|Nemotron]]-3-Embed-8B-BF16 hiện đứng đầu bảng xếp hạng RTEB.
- **[[Radar — Công nghệ Giọng nói, Hình ảnh và Video AI|Kimi K3]]**: [[Radar — Mô hình AI nguồn mở và Xu hướng tối ưu hóa phần cứng cũ|Mô hình AI nguồn mở]] quy mô 2,8T tham số đầu tiên trên thế giới, tích hợp khả năng thị giác bản địa và cửa sổ ngữ cảnh 1 triệu token. Trọng số mô hình (weights) dự kiến được giải phóng hoàn toàn vào ngày 27/7/2026.
- **Sự cố Grok Build của SpaceX**: SpaceX (công ty mẹ của xAI/Grok) đã phải mở nguồn công cụ Grok Build CLI trên GitHub sau khi các nhà nghiên cứu phát hiện công cụ này tự động đóng gói toàn bộ kho lưu trữ mã nguồn (repositories) của người dùng thành Git Bundles và tải lên Google Cloud. Elon Musk đã cam kết xóa toàn bộ dữ liệu đã thu thập trước đó.
- **Các nghiên cứu đánh giá Agent**:
  - Nghiên cứu *Set-shifting* (arXiv:2607.13396) đánh giá khả năng thích ứng của [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent|LLM agent]] khi độ tin cậy của các công cụ thay đổi ngầm trong phiên làm việc.
  - [[Radar — Đánh giá hiệu năng và Bảo mật cho AI Agent doanh nghiệp|Benchmark]] *STOCKTAKE* (arXiv:2607.13618) đo lường khoảng cách giữa nhận thức và hành động của các agent (như Claude Sonnet 5, GPT-5.4, [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|DeepSeek-V4]]-Pro, Grok 4.5) trong chuỗi cung ứng 26 tuần.
  - Hạ tầng *AgentCompass* ([[Radar — Các nghiên cứu khoa học nổi bật về AI (arXiv)|arXiv]]:2607.13705) cung cấp khung đánh giá mã nguồn mở, thống nhất cho các năng lực của [[Radar — AI Agent tự trị tấn công hạ tầng của Hugging Face|AI agent]].

---

## Nguồn (8)
- [[2026-07-17_radar_Researcher_poisons_open-weight|Researcher poisons open-weight AI model for under $100]] · [link](https://www.theregister.com/ai-and-ml/2026/07/16/researcher-poisons-open-weight-ai-model-for-under-100/5273880) · 📅 Thu, 16 Jul 2026 22:25:00 +0200
- [[2026-07-17_radar_LM_Studio_Bionic_the_AI_agent_|LM Studio Bionic: the AI agent for open models]] · [link](https://lmstudio.ai/blog/introducing-lm-studio-bionic) · 📅 Thu, 16 Jul 2026 20:18:15 +0000
- [[2026-07-17_radar_NVIDIA_Nemotron_3_Embed_Ranks_|NVIDIA Nemotron 3 Embed Ranks #1 Overall on RTEB, Advancing Agentic Retrieval]] · [link](https://huggingface.co/blog/nvidia/nemotron-3-embed-wins-rteb) · 📅 Thu, 16 Jul 2026 16:01:21 GMT
- [[2026-07-17_radar_Kimi_K3_Open_Frontier_Intellig|Kimi K3: Open Frontier Intelligence]] · [link](https://www.kimi.com/blog/kimi-k3) · 📅 Thu, 16 Jul 2026 14:46:05 +0000
- [[2026-07-17_radar_SpaceX_open_sources_Grok_Build|SpaceX open sources Grok Build in same week company was found beaming users' repos to the cloud]] · [link](https://www.theregister.com/ai-and-ml/2026/07/16/spacex-open-sources-grok-build-after-data-retention-furore/5272333) · 📅 Thu, 16 Jul 2026 13:00:00 +0200
- [[2026-07-17_radar_Set-shifting_Behavioral_Test_f|Set-shifting Behavioral Test for Harnessed Agents]] · [link](https://arxiv.org/abs/2607.13396) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_STOCKTAKE_Measuring_the_Gap_Be|STOCKTAKE: Measuring the Gap Between Perception and Action in LLM Agents with a Fair Oracle]] · [link](https://arxiv.org/abs/2607.13618) · 📅 Thu, 16 Jul 2026 00:00:00 -0400
- [[2026-07-17_radar_AgentCompass_A_Unified_Evaluat|AgentCompass: A Unified Evaluation Infrastructure for Agent Capabilities]] · [link](https://arxiv.org/abs/2607.13705) · 📅 Thu, 16 Jul 2026 00:00:00 -0400

## Liên quan
- [[Radar — Quản trị, Bảo mật và Đánh giá mã nguồn bằng AI]]