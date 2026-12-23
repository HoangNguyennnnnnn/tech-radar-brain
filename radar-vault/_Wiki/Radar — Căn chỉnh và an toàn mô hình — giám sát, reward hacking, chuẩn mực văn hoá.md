---
aliases:
- alignment
- reward hacking
- CoT monitoring
- introspection
- an toàn trẻ em
- DPO
- entropy mục tiêu
- hội thoại nhiều lượt
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: '2026-12-05'
---

# Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá

> 🔬 Nghiên cứu · 15 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Giám sát khó dần: mô hình như GPT-6 Astra suy luận nhiều mà không có [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|chain-of-thought]] giám sát được — đề xuất kiến trúc phân ngăn 'giám sát được từ thiết kế' [[2026-11-27_radar_Monitorable-by-design_architec|nguồn]]; huấn luyện mô hình tự quan sát để báo cáo [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|reward hacking]], lừa dối, xu nịnh [[2026-11-21_radar_Training_Language_Models_for_I|nguồn]]; [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|tối ưu prompt]] làm [[Radar — Huấn luyện agent bằng học tăng cường — phần thưởng, dữ liệu SFT, thời gian thực|reward hacking]] 'đọc được' [[2026-12-01_radar_Prompt_Optimization_Makes_Rewa|nguồn]].
- [[Radar — Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude|Đánh giá an toàn]]: [[Radar — Quản trị và an toàn AI|rủi ro]] của chính quá trình đánh giá khi agent tự lập kế hoạch, dùng tool [[2026-11-21_radar_Safe_AI_Evaluation_A_Systems_P|nguồn]]; an toàn trẻ em ngoài các prompt gọi tên tác hại [[2026-11-24_radar_Beyond_Prompt_Heuristics_Asses|nguồn]]; VLM bằng tiếng Nhật (MSTS) [[2026-11-27_radar_Multimodal_Safety_Evaluation_o|nguồn]]; khôi phục an toàn cho LLM suy luận mã nguồn mở [[2026-11-27_radar_Evaluation_and_Restoration_of_|nguồn]].
- Hành vi mô hình: dấu hiệu nói dối trong 150 ván Ma sói của 12 mô hình [[2026-11-27_radar_Tells_of_a_Lying_Machine_Analy|nguồn]]; phân xử chỉ thị [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|persona]] mâu thuẫn [[2026-11-24_radar_Silent_Arbitration_How_Large_L|nguồn]]; làm mô hình tin sự thật sai chỉ bằng prompt [[2026-11-21_radar_Can_you_make_models_believe_fa|nguồn]].
- Căn chỉnh đa mục tiêu, đa văn hoá: chuẩn mực văn hoá theo ngữ cảnh (NORMCRAFT) [[2026-11-27_radar_NORMCRAFT_Cultural_Norm_Genera|nguồn]], căn chỉnh lúc giải mã (Swiss-Knife) [[2026-11-21_radar_Swiss-Knife_A_Framework_for_Re|nguồn]], post-training ở mức niềm tin [[2026-11-21_radar_What_a_Calibrated_Probability_|nguồn]].
- Tính trước tác động của câu trả lời lên hành vi người dùng ở lượt sau thay vì tối ưu từng câu [[2026-12-03_radar_Imagine_Before_You_Answer_Infe|nguồn]]; DPO có entropy mục tiêu để tránh phân phối token quá nhọn [[2026-12-03_radar_Target-Entropy_Direct_Preferen|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá (chi tiết)|Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá — chi tiết]]

## Nguồn (15)
- [[2026-12-03_radar_Imagine_Before_You_Answer_Infe|Imagine Before You Answer: Inference-Time Planning for Multi-Turn Dialogue]] · [link](https://arxiv.org/abs/2612.02814) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Target-Entropy_Direct_Preferen|Target-Entropy Direct Preference Optimization]] · [link](https://arxiv.org/abs/2612.03195) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-01_radar_Prompt_Optimization_Makes_Rewa|Prompt Optimization Makes Reward Hacking Legible]] · [link](https://arxiv.org/abs/2611.35282) · 📅 Tue, 01 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Tells_of_a_Lying_Machine_Analy|Tells of a Lying Machine: Analyzing LLM-Generated Strategic Dialogue in Chinese Werewolf]] · [link](https://arxiv.org/abs/2611.33747) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_NORMCRAFT_Cultural_Norm_Genera|NORMCRAFT: Cultural Norm Generation for Context-Aware Language Model Alignment]] · [link](https://arxiv.org/abs/2611.33726) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Multimodal_Safety_Evaluation_o|Multimodal Safety Evaluation of Vision-Language Models in Japanese]] · [link](https://arxiv.org/abs/2611.33789) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Monitorable-by-design_architec|Monitorable-by-design architectures for a post-Astra world: a compartmentalization-based approach]] · [link](https://arxiv.org/abs/2611.31610) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Evaluation_and_Restoration_of_|Evaluation and Restoration of Safety in Reasoning-Tuned LLMs]] · [link](https://arxiv.org/abs/2611.33515) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Silent_Arbitration_How_Large_L|Silent Arbitration: How Large Language Models Resolve Co-Authoritative Conflicting Instructions]] · [link](https://arxiv.org/abs/2611.27444) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Beyond_Prompt_Heuristics_Asses|Beyond Prompt Heuristics: Assessing Child Safety Alignment in LLMs]] · [link](https://arxiv.org/abs/2611.26965) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_What_a_Calibrated_Probability_|What a Calibrated Probability Hides: Belief-Level Post-Training for Decision Models]] · [link](https://arxiv.org/abs/2611.25168) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Training_Language_Models_for_I|Training Language Models for Introspective Oversight]] · [link](https://arxiv.org/abs/2611.23365) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Swiss-Knife_A_Framework_for_Re|Swiss-Knife: A Framework for Reconfigurable Externalised Multi-Objective Alignment at Decode Time]] · [link](https://arxiv.org/abs/2609.22226) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Safe_AI_Evaluation_A_Systems_P|Safe AI Evaluation: A Systems Perspective]] · [link](https://arxiv.org/abs/2611.24987) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Can_you_make_models_believe_fa|Can you make models believe false facts in the prompt?]] · [link](https://arxiv.org/abs/2611.23938) · 📅 Fri, 20 Nov 2026 00:00:00 -0500

## Liên quan
- [[Radar — Tiến bộ trong Chẩn đoán, Giám sát và Kiểm soát AI Agent]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]