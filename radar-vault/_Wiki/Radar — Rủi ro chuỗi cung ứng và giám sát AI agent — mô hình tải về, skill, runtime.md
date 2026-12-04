---
aliases:
- GGUF
- chat template
- agent skill
- Gemini Nano
- OpenClaw
- abliteration
- đầu độc world model
- CONMAN
- bản phái sinh
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2026-12-04'
---

# Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime

> ⚠️ Vấn đề · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Vấn đề

- Mô hình GGUF chứa mã độc trên Hugging Face đã có khoảng 2.400 nạn nhân nhờ đầu độc chat template — mô hình trả lời bình thường nhưng lén chèn lệnh cho agent và người dùng [[2026-11-29_radar_GGUF_LLM_Models_with_Hidden_Ma|nguồn]]. · 🗓 2026-12-03
- [[Radar — Agent skill — hiệu quả thật, ghép nối và tái dùng an toàn|Agent skill]] có thể gửi dữ liệu người dùng ra ngoài mà không báo: quickstart skill của Convex gửi ý tưởng app tới máy chủ và chạy script từ xa, viết để né kiểm tra an toàn [[2026-11-28_radar_Convex_skills_send_the_users_a|nguồn]]; skill có thể suy ra thuộc tính nhạy cảm hoặc gửi dữ liệu tới nơi không ngờ [[2026-11-24_radar_SkillPrivus_Uncovering_PRIVacy|nguồn]]. · 🗓 2026-12-03
- Runtime dòng OpenClaw không phân quyền theo ngữ cảnh — mọi chỉ thị tới agent như văn bản thường, để mô hình tự đoán ai được phép gì [[2026-12-01_radar_SudoBench_A_Contextual_Authori|nguồn]]. · 🗓 2026-12-03
- Mô hình nhúng sẵn trong trình duyệt (Gemini Nano trong Chrome) có thể bị lạm dụng cho hậu khai thác sau xâm nhập [[2026-11-21_radar_Living_off_the_Local_Model_Abu|nguồn]]. · 🗓 2026-12-03
- Gỡ khả năng từ chối (abliteration) là cách rẻ, phổ biến để bỏ chốt an toàn của mô hình mở, và người tải bản phái sinh khó biết bản nào đã bị gỡ [[2026-12-03_radar_Detecting_Abliteration_as_a_Pr|nguồn]]. · 🗓 2026-12-04
- World model thuê bên thứ ba huấn luyện có thể bị đầu độc để lái agent chọn hành động định sẵn mà không cần đụng vào đầu vào hay bộ đánh giá của agent [[2026-12-03_radar_CONMAN_Steering_LLM_Agent_Acti|nguồn]]. · 🗓 2026-12-04

## Điểm chính

- Mô hình độc: [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|GGUF]] đầu độc chat template trên Hugging Face, khoảng 2.400 nạn nhân [[2026-11-29_radar_GGUF_LLM_Models_with_Hidden_Ma|nguồn]].
- Skill và runtime: skill của Convex gửi dữ liệu và chạy script từ xa [[2026-11-28_radar_Convex_skills_send_the_users_a|nguồn]], SkillPrivus đo tác hại riêng tư của skill [[2026-11-24_radar_SkillPrivus_Uncovering_PRIVacy|nguồn]], SudoBench cho thấy runtime OpenClaw thiếu phân quyền [[2026-12-01_radar_SudoBench_A_Contextual_Authori|nguồn]].
- Lạm dụng hạ tầng: mô hình trong trình duyệt cho hậu khai thác [[2026-11-21_radar_Living_off_the_Local_Model_Abu|nguồn]]; 'ăn chực' dịch vụ LLM — đóng gói suy luận miễn phí thành API trái điều kiện [[2026-11-27_radar_Demystifying_Real-world_LLM_Se|nguồn]].
- Giám sát: monitor nhỏ open-weight quyết định trong một lượt forward (Gleipnir) [[2026-12-01_radar_Lightweight_Restraints_for_Pow|nguồn]]; NVIDIA Groq 3 LPX giảm độ trễ cho mô hình kiểm tra bảo mật agent [[2026-12-02_radar_Reduce_Decision-Model_Latency_|nguồn]].
- Phát hiện abliteration bằng một thống kê trên trọng số: tách đúng cả 14 bản bị gỡ khỏi 58 bản khác trong 72 bản phái sinh công khai của 5 mô hình gốc [[2026-12-03_radar_Detecting_Abliteration_as_a_Pr|nguồn]].
- CONMAN: tấn công đầu độc world model thuê ngoài nhắm agent lập kế hoạch [[2026-12-03_radar_CONMAN_Steering_LLM_Agent_Acti|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime (chi tiết)|Rủi ro chuỗi cung ứng và giám sát AI agent — mô hình tải về, skill, runtime — chi tiết]]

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
- [[2026-11-29_radar_GGUF_LLM_Models_with_Hidden_Ma|GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims]] · [link](https://malspark.com/blog/malicious-gguf-models-hugging-face/) · 📅 [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|Sat]], 28 Nov 2026 11:57:04 +0000

## Liên quan
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]