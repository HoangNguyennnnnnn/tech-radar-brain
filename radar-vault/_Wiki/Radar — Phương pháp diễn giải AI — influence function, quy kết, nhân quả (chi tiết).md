---
type: note
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-28'
---

# Phương pháp diễn giải AI — influence function, quy kết, nhân quả — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả]] · 11 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

6 bài arXiv đánh giá và cải tiến chính các phương pháp diễn giải.

- Đánh giá có kiểm soát [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|influence functions]]: lần đầu kiểm tra có hệ thống xem các mẫu huấn luyện 'có ảnh hưởng' ở quy mô pretraining LLM có đúng là liên quan đến đầu ra. [[2026-11-28_radar_Under_the_Influence_--_of_What|nguồn]]
- Đánh giá phân tầng các phương pháp diễn giải AI: khi AI triển khai vào hệ xã hội–kỹ thuật, không phải phương pháp nào cũng đóng góp như nhau cho an toàn và khả năng phản biện. [[2026-11-27_radar_Not_All_Interpretation_Methods|nguồn]]
- Trừu tượng nhân quả kiến tạo (tự dựng mô hình nhân quả cấp cao thay vì đề xuất rồi kiểm) và nghiên cứu điển hình trong diễn giải cơ chế. [[2026-11-27_radar_Constructive_Causal_Abstractio|nguồn]]
- LLM có biết từ nào lái suy luận của mình không? Phát hiện 'Phantom Context Influence': [[Radar — Đo và hiểu năng lực suy luận của LLM — câu đố, không gian, theo dõi trạng thái|chuỗi suy luận]] bị một số từ trong ngữ cảnh lái quá mức. [[2026-11-24_radar_Do_Language_Models_Know_Which_|nguồn]]
- Dải ổn định cho quy kết đặc trưng: dùng lõi, nucleolus, tập thương lượng của trò chơi phương sai giải thích để bổ sung cho giá trị Shapley vốn chỉ cho một con số mỗi đặc trưng. [[2026-11-21_radar_Stability_Bands_for_Feature_At|nguồn]]
- 'Before the Choice': khung bằng chứng nghiên cứu biểu diễn 'hướng tới tương lai' trong LLM — quyết định quan sát được không cho biết phương án nào đã được cân nhắc bên trong. [[2026-11-21_radar_Before_the_Choice_An_Evidentia|nguồn]]

**🔄 Bổ sung 2026-12-04:**
5 bài arXiv (3/12) về diễn giải mạng nơ-ron.

- Khám phá mạch nhận biết vai trò: một thành phần có thể đóng vai khác nhau ở vị trí token khác nhau, nên mặt nạ theo vị trí cho mạch thưa hơn [[2026-12-03_radar_Same_Component_Different_Role_|nguồn]]
- ProtoCDisco: khám phá khái niệm thị giác không giám sát từ biểu diễn của [[Radar — Chuỗi thời gian và luồng dữ liệu — mô hình nền, drift, autoscaling|mô hình nền]], gom mẫu lặp lại thành bộ từ vựng có cấu trúc [[2026-12-03_radar_ProtoCDisco_Unsupervised_Conce|nguồn]]
- Nơ-ron của mô hình thị giác thường mã hoá nhiều khái niệm ở mọi lớp; đề xuất mô tả nhiều khái niệm cho mỗi [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|đặc trưng]] thay vì một mô tả cho mỗi nơ-ron [[2026-12-03_radar_Polysemanticity_Persists_Acros|nguồn]]
- Dùng LLM khám phá nhiều mô hình nút cổ chai khái niệm (CBM) tốt ngang nhau, giúp người dùng kiểm tra cách mô hình ra quyết định [[2026-12-03_radar_LLM-Assisted_Exploration_of_Eq|nguồn]]
- Học dạng [[Radar — Phương pháp diễn giải AI — influence function, quy kết, nhân quả|Schur]] dễ diễn giải cho ma trận trọng số hồi quy, đọc động lực mạng như một mạch ẩn gồm các khối chức năng [[2026-12-03_radar_Learning_interpretable_Schur_f|nguồn]]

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

## Liên quan
- [[Radar — Đánh giá và Phương pháp luận AI]]