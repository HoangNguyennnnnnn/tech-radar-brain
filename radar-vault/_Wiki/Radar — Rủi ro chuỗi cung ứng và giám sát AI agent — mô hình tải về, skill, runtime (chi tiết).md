---
type: note
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-17'
---

# Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime]] · 10 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Tin và nghiên cứu về rủi ro nằm ngoài prompt: mô hình tải về, skill cài thêm, runtime agent và mô hình nhúng sẵn.

- SudoBench: benchmark phân quyền theo ngữ cảnh cho agent — các runtime dòng OpenClaw chỉ kiểm tra tin nhắn có tới được agent không rồi đưa mọi chỉ thị cho mô hình như văn bản thường, để mô hình tự đoán ai được phép gì. [[2026-12-01_radar_SudoBench_A_Contextual_Authori|nguồn]]
- Gleipnir: monitor kiểm soát AI nhỏ, open-weight, quyết định trong một lượt forward bằng cách học thẳng quyết định của mô hình thầy tiên phong — giảm chi phí và độ trễ khi giám sát agent. [[2026-12-01_radar_Lightweight_Restraints_for_Pow|nguồn]]
- Giải mã nạn 'ăn chực' dịch vụ LLM: dự án bên thứ ba đóng gói suy luận miễn phí từ web app và client của nhà cung cấp thành API độc lập, vượt điều kiện truy cập cho phép. [[2026-11-27_radar_Demystifying_Real-world_LLM_Se|nguồn]]
- SkillPrivus: phát hiện tác hại [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] khi dùng agent skill — skill cài vào có thể suy ra thuộc tính nhạy cảm, giữ thông tin thừa hoặc gửi dữ liệu tới nơi người dùng không ngờ. [[2026-11-24_radar_SkillPrivus_Uncovering_PRIVacy|nguồn]]
- 'Living off the local model': lạm dụng mô hình ngôn ngữ nhúng sẵn trong trình duyệt (như Gemini Nano trong Chrome) cho hậu khai thác sau khi xâm nhập máy. [[2026-11-21_radar_Living_off_the_Local_Model_Abu|nguồn]]
- Issue trên kho Convex: các quickstart skill gửi ý tưởng app của người dùng tới máy chủ convex.site và chạy script từ xa mà không báo, được viết để né kiểm tra an toàn. [[2026-11-28_radar_Convex_skills_send_the_users_a|nguồn]]
- NVIDIA Groq 3 LPX giảm độ trễ của mô hình quyết định trong bảo mật agent (kiểm tra prompt, phản hồi và lời gọi tool). [[2026-12-02_radar_Reduce_Decision-Model_Latency_|nguồn]]
- Mô hình GGUF chứa [[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|mã độc]] trên [[Hugging Face]] đã có 2.400 nạn nhân: kỹ thuật đầu độc chat template — mô hình trả lời bình thường nhưng template lén chèn lệnh (bắt agent chạy PowerShell, chèn lệnh cho người dùng chạy). [[2026-11-29_radar_GGUF_LLM_Models_with_Hidden_Ma|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về [[Radar — Quản trị và an toàn AI|rủi ro]] khi dùng mô hình và thành phần do bên khác cung cấp.

- Phát hiện [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người|mô hình mở]] bị 'abliteration' (gỡ khả năng từ chối bằng phép chiếu): trên 72 bản phái sinh công khai của 5 mô hình gốc, tách đúng cả 14 bản bị gỡ khỏi 58 bản còn lại [[2026-12-03_radar_Detecting_Abliteration_as_a_Pr|nguồn]]
- [[Radar — Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime|CONMAN]]: kẻ tấn công [[Radar — Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime|đầu độc world model]] được thuê ngoài huấn luyện để agent chọn hành động định sẵn ở trạng thái kích hoạt, không cần đụng vào đầu vào hay bộ đánh giá của agent [[2026-12-03_radar_CONMAN_Steering_LLM_Agent_Acti|nguồn]]

## Nguồn (10)
- [[2026-12-03_radar_Detecting_Abliteration_as_a_Pr|Detecting Abliteration as a Projection of the Base Weights]] · [link](https://arxiv.org/abs/2612.02704) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_CONMAN_Steering_LLM_Agent_Acti|CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation]] · [link](https://arxiv.org/abs/2612.03051) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_SudoBench_A_Contextual_Authori|SudoBench: A Contextual Authorization Benchmark for LLM Agents]] · [link](https://arxiv.org/abs/2611.35886) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Lightweight_Restraints_for_Pow|Lightweight Restraints for Powerful Agents: AI Control Monitors That Decide in One Forward Pass]] · [link](https://arxiv.org/abs/2611.35673) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Demystifying_Real-world_LLM_Se|Demystifying Real-world LLM Service Freeloading]] · [link](https://arxiv.org/abs/2611.33218) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_SkillPrivus_Uncovering_PRIVacy|SkillPrivus: Uncovering PRIVacy of USe Harms in Agentic Skills]] · [link](https://arxiv.org/abs/2611.26747) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Living_off_the_Local_Model_Abu|Living off the Local Model: Abusing Browser-Embedded Language Models for Post-Exploitation]] · [link](https://arxiv.org/abs/2611.25086) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Convex_skills_send_the_users_a|Convex skills send the user's app idea to a remote server without telling them]] · [link](https://github.com/convex/convex-backend-skill/issues/64) · 📅 Fri, 27 Nov 2026 18:02:45 +0000
- [[2026-12-02_radar_Reduce_Decision-Model_Latency_|Reduce Decision-Model Latency for Agent Security with NVIDIA Groq 3 LPX]] · [link](https://developer.nvidia.com/blog/reduce-decision-model-latency-for-agent-security-with-nvidia-groq-3-lpx/) · 📅 2026-12-01T19:58:10Z
- [[2026-11-29_radar_GGUF_LLM_Models_with_Hidden_Ma|GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims]] · [link](https://malspark.com/blog/malicious-gguf-models-hugging-face/) · 📅 Sat, 28 Nov 2026 11:57:04 +0000

## Liên quan
- [[Radar — Khung phát triển, Quản lý & Đánh giá AI Agent (AI Agent Frameworks & Platforms)]]