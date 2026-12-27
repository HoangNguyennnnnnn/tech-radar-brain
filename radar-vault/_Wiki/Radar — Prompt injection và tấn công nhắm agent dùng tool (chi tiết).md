---
type: note
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
updated: '2026-12-27'
---

# Prompt injection và tấn công nhắm agent dùng tool — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Prompt injection và tấn công nhắm agent dùng tool]] · 8 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

8 bài arXiv về tấn công và phòng thủ cho agent LLM dùng tool, VLM và agent chạy trên thiết bị.

- Trident: kiến trúc 3 LLM bảo vệ hệ agent động trước prompt injection gián tiếp, khi dữ liệu ngoài không tin cậy được phép quyết định hành động kế tiếp. [[2026-12-01_radar_Trident_A_Tri-LLM_Architecture|nguồn]]
- MINE: phòng thủ prompt injection gián tiếp trong RAG không cần huấn luyện, dựa trên thông tin tương hỗ và phương sai [[Radar — Nghiên cứu RAG và truy xuất — mâu thuẫn tri thức, embedding, reranker|embedding]] thay vì phản ứng sau từng kiểu tấn công. [[2026-11-28_radar_MINE_A_Training-Free_Defense_a|nguồn]]
- FORK: đồng tiến hoá kỹ năng giải thích từ chối an toàn và kỹ năng ra quyết định trước kẻ tấn công đọc mọi lời từ chối — từ chối cứng làm người dùng thật kẹt, giải thích lại chỉ đường cho kẻ tấn công. [[2026-11-28_radar_FORK_Co-Evolving_Safe_Disclosu|nguồn]]
- TACT-Bench: kiểm thử các mối đe doạ hội thoại thích ứng nhắm vào [[Radar — Prompt injection và tấn công nhắm agent dùng tool|agent dùng tool]], bổ sung cho benchmark kênh tool bị chiếm hay tấn công nhiều lượt. [[2026-11-27_radar_TACT-Bench_Testing_Adaptive_Co|nguồn]]
- ContextLure: kẻ tấn công quan sát được lịch sử hội thoại lành tính (kết quả tác vụ, mối lo, ràng buộc của người dùng) dùng chính nó để prompt injection gián tiếp vào agent. [[2026-11-27_radar_ContextLure_Exploiting_Benign_|nguồn]]
- Antares-Smaug: tấn công 6 decision model Laya bằng 81 kiểu chỉnh sửa lập trình (tên đối kháng, token, viết lại) — bộ lọc làm sạch bỏ sót các biến thể chưa thấy. [[2026-11-27_radar_Antares-Smaug_Adversarial_Name|nguồn]]
- AVERT: xoá giá trị bất thường kèm kiểm tra phản hồi để chống prompt injection bằng ảnh — ảnh nhiễu đối kháng ép VLM trả nội dung của kẻ tấn công (tool call độc, link, quảng cáo). [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|nguồn]]
- Tiền lệ đúng lại dẫn agent LLM trên thiết bị tới vi phạm chính sách: agent nhỏ trên máy — chốt chặn cuối trước hành động không đảo ngược — bị chính các quyết định đúng trước đó kéo vào vi phạm. [[2026-11-24_radar_Correct_Precedents_Induce_Poli|nguồn]]

## Nguồn (8)
- [[2026-12-01_radar_Trident_A_Tri-LLM_Architecture|Trident: A Tri-LLM Architecture for Securing Dynamic Agentic AI Systems]] · [link](https://arxiv.org/abs/2611.35150) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_MINE_A_Training-Free_Defense_a|MINE: A Training-Free Defense against Indirect Prompt Injection via Mutual Information and Embedding Variance]] · [link](https://arxiv.org/abs/2611.34188) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_FORK_Co-Evolving_Safe_Disclosu|FORK: Co-Evolving Safe Disclosure and Decision Skills Against Attackers Who Read Every Refusal]] · [link](https://arxiv.org/abs/2611.33879) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_TACT-Bench_Testing_Adaptive_Co|TACT-Bench: Testing Adaptive Conversational Threats against Tool-Use Agents]] · [link](https://arxiv.org/abs/2611.31756) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_ContextLure_Exploiting_Benign_|ContextLure: Exploiting Benign Conversation History for Indirect Prompt Injection]] · [link](https://arxiv.org/abs/2611.31424) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Antares-Smaug_Adversarial_Name|Antares-Smaug: Adversarial Names, Tokens and Attack Rewrites: Sanitisers Miss Unseen Generalisations]] · [link](https://arxiv.org/abs/2611.31347) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_AVERT_Anomalous_Value_Erasure_|AVERT: Anomalous Value Erasure with Response Testing against Visual Prompt Injection]] · [link](https://arxiv.org/abs/2611.33532) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Correct_Precedents_Induce_Poli|Correct Precedents Induce Policy Violations in On-Device LLM Agents]] · [link](https://arxiv.org/abs/2611.27216) · 📅 Mon, 23 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tấn công thao túng lựa chọn công cụ của AI Agent thông qua mô tả]]