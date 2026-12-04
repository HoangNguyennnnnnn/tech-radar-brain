---
aliases:
- influence functions
- Shapley
- trừu tượng nhân quả
- diễn giải
- chain-of-thought
- circuit discovery
- đa nghĩa nơ-ron
- concept bottleneck
- Schur
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
type: note
updated: 2026-12-04
---

# Phương pháp diễn giải AI — influence function, quy kết, nhân quả

> 🔬 Nghiên cứu · 11 nguồn · 🗓 🔄 Cập nhật 2026-12-04

## Điểm chính

- Kiểm tra lại công cụ diễn giải: influence functions ở quy mô pretraining LLM có chỉ đúng mẫu huấn luyện liên quan không [[2026-11-28_radar_Under_the_Influence_--_of_What|nguồn]]; dải ổn định bổ sung cho giá trị Shapley [[2026-11-21_radar_Stability_Bands_for_Feature_At|nguồn]]; đánh giá phân tầng các phương pháp theo mức đóng góp cho an toàn [[2026-11-27_radar_Not_All_Interpretation_Methods|nguồn]].
- Điều gì lái suy luận: 'Phantom Context Influence' — một số từ trong ngữ cảnh lái [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] quá mức [[2026-11-24_radar_Do_Language_Models_Know_Which_|nguồn]]; nghiên cứu các phương án mô hình đã cân nhắc trước khi chọn [[2026-11-21_radar_Before_the_Choice_An_Evidentia|nguồn]].
- Trừu tượng nhân quả kiến tạo cho diễn giải cơ chế [[2026-11-27_radar_Constructive_Causal_Abstractio|nguồn]].
- Khám phá mạch nhận biết vai trò theo vị trí token cho mạch thưa hơn [[2026-12-03_radar_Same_Component_Different_Role_|nguồn]]; nơ-ron mô hình thị giác mã hoá nhiều khái niệm ở mọi lớp [[2026-12-03_radar_Polysemanticity_Persists_Acros|nguồn]].
- Khái niệm và cấu trúc dễ đọc: khám phá khái niệm thị giác không giám sát (ProtoCDisco) [[2026-12-03_radar_ProtoCDisco_Unsupervised_Conce|nguồn]]; nhiều mô hình nút cổ chai khái niệm tốt ngang nhau (CBM) [[2026-12-03_radar_LLM-Assisted_Exploration_of_Eq|nguồn]]; dạng Schur cho ma trận hồi quy [[2026-12-03_radar_Learning_interpretable_Schur_f|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả (chi tiết)|Phương pháp diễn giải AI — influence function, quy kết, nhân quả — chi tiết]]

## Nguồn (11)
- [[2026-12-03_radar_Same_Component_Different_Role_|Same Component, Different Role: Automatic Role-Aware Circuit Discovery]] · [link](https://arxiv.org/abs/2612.03340) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_ProtoCDisco_Unsupervised_Conce|ProtoCDisco: Unsupervised Concept Discovery using Foundation Model Representations]] · [link](https://arxiv.org/abs/2612.02829) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Polysemanticity_Persists_Acros|Polysemanticity Persists Across Layers: Multi-Concept Feature Descriptions for Vision Models]] · [link](https://arxiv.org/abs/2612.02560) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_LLM-Assisted_Exploration_of_Eq|LLM-Assisted Exploration of Equally Good Concept Bottleneck Models]] · [link](https://arxiv.org/abs/2612.03059) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Learning_interpretable_Schur_f|Learning interpretable Schur forms of recurrent weight matrices]] · [link](https://arxiv.org/abs/2612.02840) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Under_the_Influence_--_of_What|Under the Influence -- of What? A Controlled Evaluation of Influence Functions]] · [link](https://arxiv.org/abs/2611.34373) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Not_All_Interpretation_Methods|Not All Interpretation Methods Are Created Equal: Tiered Evaluation of AI Interpretability]] · [link](https://arxiv.org/abs/2611.31833) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Constructive_Causal_Abstractio|Constructive Causal Abstraction and a Case Study in Mechanistic Interpretability]] · [link](https://arxiv.org/abs/2611.31795) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Do_Language_Models_Know_Which_|Do Language Models Know Which Words Steer Their Reasoning?]] · [link](https://arxiv.org/abs/2611.27317) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Stability_Bands_for_Feature_At|Stability Bands for Feature Attribution: The Core, the Nucleolus and the Bargaining Set of Explained-Variance Games]] · [link](https://arxiv.org/abs/2611.25238) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Before_the_Choice_An_Evidentia|Before the Choice: An Evidential Framework for Studying Prospective Representations in Language Models]] · [link](https://arxiv.org/abs/2611.25170) · 📅 Fri, 20 Nov 2026 00:00:00 -0500