---
type: note
source_count: 15
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-25'
---

# Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá]] · 15 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

13 bài arXiv về căn chỉnh, giám sát và [[Radar — Anthropic công bố hai báo cáo kỹ thuật về căn chỉnh và đánh giá Claude|đánh giá an toàn]] mô hình ngôn ngữ.

- Dùng [[Radar — Giảm chi phí LLM — định tuyến, cascade, System-1 và tối ưu prompt|tối ưu prompt]] để reward hacking trở nên 'đọc được': tăng phần thưởng bằng sửa chỉ dẫn thay vì trọng số, nên cách lách hàm thưởng hiện ra thành chữ. [[2026-12-01_radar_Prompt_Optimization_Makes_Rewa|nguồn]]
- Dấu hiệu của 'cỗ máy nói dối': phân tích 5.404 phát ngôn từ 150 ván Ma sói (phiên bản Trung Quốc) do 12 mô hình chơi, so sói thường với dân làng thường. [[2026-11-27_radar_Tells_of_a_Lying_Machine_Analy|nguồn]]
- NORMCRAFT: sinh chuẩn mực văn hoá theo ngữ cảnh để căn chỉnh LLM — suy ra chuẩn mực xã hội ngầm từ tình huống và bối cảnh văn hoá. [[2026-11-27_radar_NORMCRAFT_Cultural_Norm_Genera|nguồn]]
- Đánh giá an toàn đa phương thức VLM bằng tiếng Nhật: mở rộng bộ MSTS (Röttger và cộng sự, 2025) sang tiếng Nhật làm ngôn ngữ thứ 12. [[2026-11-27_radar_Multimodal_Safety_Evaluation_o|nguồn]]
- Kiến trúc 'giám sát được từ thiết kế' cho thời hậu Astra: mô hình tiên phong như GPT-6 Astra suy luận nhiều mà không có [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|chain-of-thought]] giám sát được, CoT ngày càng khó đọc — đề xuất phân ngăn hệ thống. [[2026-11-27_radar_Monitorable-by-design_architec|nguồn]]
- Đánh giá và khôi phục an toàn cho LLM mã nguồn mở được tinh chỉnh để suy luận (như VibeThinker) — phổ biến rộng nhưng thiếu kiểm soát và guardrail ngoài. [[2026-11-27_radar_Evaluation_and_Restoration_of_|nguồn]]
- 'Phân xử thầm lặng': LLM xử lý thế nào các chỉ thị [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|persona]] đồng thẩm quyền nhưng mâu thuẫn khi prompt không cho quy tắc ưu tiên. [[2026-11-24_radar_Silent_Arbitration_How_Large_L|nguồn]]
- Vượt khỏi [[Radar — Tối ưu hoá và lập kế hoạch — tổ hợp, Bayes, LLM sinh heuristic|heuristic]] prompt: đánh giá căn chỉnh [[Radar — Căn chỉnh và an toàn mô hình — giám sát, reward hacking, chuẩn mực văn hoá|an toàn trẻ em]] của LLM ở cả tình huống không gọi tên loại tác hại một cách tường minh. [[2026-11-24_radar_Beyond_Prompt_Heuristics_Asses|nguồn]]
- Điều một xác suất đã hiệu chỉnh che giấu: [[Radar — Huấn luyện suy luận cho LLM — RLVR, phần thưởng từ giám khảo, suy luận tiềm ẩn|post-training]] ở mức niềm tin cho [[Radar — Mô hình toán học về mức độ hiểu tài liệu nghiên cứu của con người|decision model]], phân biệt bất đồng giữa những người tự tin với [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] của người cùng quan điểm. [[2026-11-21_radar_What_a_Calibrated_Probability_|nguồn]]
- Huấn luyện mô hình ngôn ngữ để tự quan sát phục vụ giám sát — reward hacking, lừa dối, xu nịnh khó thấy trong transcript, còn hỏi lại thì không đáng tin vì mô hình không được dạy báo cáo. [[2026-11-21_radar_Training_Language_Models_for_I|nguồn]]
- Swiss-Knife: khung căn chỉnh đa mục tiêu đặt bên ngoài mô hình, cấu hình lại được ngay lúc giải mã. [[2026-11-21_radar_Swiss-Knife_A_Framework_for_Re|nguồn]]
- [[Radar — Khóa Học Đánh Giá Hệ Thống AI Do Google và Kaggle Tổ Chức|Đánh giá AI]] an toàn nhìn từ hệ thống: khi agent tự lập lại kế hoạch, thử lại, dùng tool, uỷ thác trong lúc bị đánh giá, năng lực hay hành vi không lường trước có thể xuất hiện mà kiểm soát hiện có không chặn được. [[2026-11-21_radar_Safe_AI_Evaluation_A_Systems_P|nguồn]]
- Có làm mô hình tin sự thật sai chỉ bằng prompt được không — thay cho [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] tài liệu tổng hợp cho từng bộ niềm tin, phục vụ đánh giá căn chỉnh và 'model organism'. [[2026-11-21_radar_Can_you_make_models_believe_fa|nguồn]]

**🔄 Bổ sung 2026-12-04:**
2 bài arXiv (3/12) về căn chỉnh hành vi hội thoại và tối ưu theo ưu tiên.

- Lập kế hoạch lúc suy luận cho hội thoại nhiều lượt: tính trước câu trả lời sẽ ảnh hưởng hành vi người dùng ở lượt sau, thay vì chỉ tối ưu từng câu [[2026-12-03_radar_Imagine_Before_You_Answer_Infe|nguồn]]
- DPO có entropy mục tiêu: kiểm soát độ tự tin của chính sách trên câu được ưa thích, tránh phân phối token quá nhọn [[2026-12-03_radar_Target-Entropy_Direct_Preferen|nguồn]]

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
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]