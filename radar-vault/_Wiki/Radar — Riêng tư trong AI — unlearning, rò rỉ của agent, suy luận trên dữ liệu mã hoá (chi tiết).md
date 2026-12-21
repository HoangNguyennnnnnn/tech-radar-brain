---
source_count: 11
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá]] · 11 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Một tin và 7 bài arXiv về [[Radar — Quản trị và an toàn AI|rủi ro]] và kỹ thuật bảo vệ [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] khi dùng AI.

- [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|Kiểm toán]] [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] theo tần suất cho mô hình [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] trên dữ liệu nhạy cảm — thông tin một người xuất hiện nhiều lần dễ bị ghi nhớ, nhưng ghi nhớ chưa chắc trích xuất được. [[2026-11-27_radar_Frequency-Conditioned_Privacy_|nguồn]]
- Tối ưu chính sách có [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư vi phân]] trong MDP tuyến tính với phần thưởng đối kháng, cho dịch vụ cá nhân hoá dùng dữ liệu nhạy cảm. [[2026-11-27_radar_Differentially_Private_Policy_|nguồn]]
- 'Xoá mà kiểm chứng được': [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|unlearning]] LLM — điểm suy luận thành viên quanh 0,5 chỉ có nghĩa nếu tập so sánh đại diện đúng hành vi sau khi xoá hợp lệ. [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|nguồn]]
- [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|Kiểm toán]] [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|unlearning]] sau huấn luyện ở mô hình ngôn ngữ khuếch tán bằng [[Radar — Sparse autoencoder và điều khiển mô hình qua đặc trưng nội bộ|sparse autoencoder]]. [[2026-11-24_radar_Auditing_Post-Training_Unlearn|nguồn]]
- SplitReAlign: căn chỉnh lại biểu diễn theo phân vùng để '[[Radar — Chưng cất tri thức, học liên tục và dữ liệu pretraining|quên]]' theo lớp trong học liên kết chia tách giữa client và server. [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|nguồn]]
- PriTabICL: in-context learning dạng bảng có [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư vi phân]] nhờ tổng hợp ví dụ theo cụm khớp tác vụ — ví dụ minh hoạ trong prompt thường chứa thông tin cá nhân. [[2026-11-21_radar_PriTabICL_Differentially_Priva|nguồn]]
- MosaicLeaks: rủi ro [[Radar — Riêng tư trong AI — unlearning, rò rỉ của agent, suy luận trên dữ liệu mã hoá|riêng tư]] khi agent deep research vừa đọc tài liệu nội bộ vừa truy vấn web — truy vấn gửi ra ngoài có thể làm lộ thông tin nhạy cảm, hiệu ứng ghép mảnh làm rủi ro tăng. [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|nguồn]]
- Bel (research preview): chạy Llama 3.1 8B trên dữ liệu mã hoá đồng cấu ở 1,7 token/giây — câu hỏi được mã hoá ngay trên thiết bị; khuyến cáo chưa gửi dữ liệu nhạy cảm thật. [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|nguồn]]

**🔄 Bổ sung 2026-12-04:**
3 bài arXiv (3/12) về quyền riêng tư trong huấn luyện, cá nhân hoá và thu thập dữ liệu.

- Teacher Replay: kiểm tra mô hình chưng cất có dùng prompt của người dùng để huấn luyện hay không; các cách kiểm tra chỉ dựa vào prompt đã công bố gần như ngang đoán mò [[2026-12-03_radar_Teacher_Replay_Effective_and_V|nguồn]]
- Khảo sát [[Radar — Sáng tác bằng LLM — đa dạng đầu ra và văn phong cá nhân|cá nhân hoá]] LLM theo kiểu liên kết (federated): từ [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] chung tới thích nghi agent không tham số, không phải gom dữ liệu cục bộ [[2026-12-03_radar_Federated_LLM_Personalization_|nguồn]]
- Track-It: bộ [[Radar — Công cụ mã nguồn mở, Lập trình và Ứng dụng năng suất|công cụ mã nguồn mở]] thu dữ liệu đa phương thức đồng bộ bằng điện thoại cho nhận dạng hoạt động người, kèm [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] và làm mờ khuôn mặt [[2026-12-03_radar_Track-It_An_Open-Source_Toolki|nguồn]]

## Nguồn (11)
- [[2026-12-03_radar_Teacher_Replay_Effective_and_V|Teacher Replay: Effective and Verifiable Auditing of Prompt Use in Distilled Language Models]] · [link](https://arxiv.org/abs/2612.02822) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Federated_LLM_Personalization_|Federated LLM Personalization: from Fine-Tuning to Non-Parametric Agent Adaptation]] · [link](https://arxiv.org/abs/2612.03187) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-03_radar_Track-It_An_Open-Source_Toolki|Track-It: An Open-Source Toolkit for Synchronized Multimodal Data Collection, Annotation, and Face Anonymization]] · [link](https://arxiv.org/abs/2612.02810) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_Frequency-Conditioned_Privacy_|Frequency-Conditioned Privacy Auditing of Fine-Tuned Language Models]] · [link](https://arxiv.org/abs/2611.31581) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Differentially_Private_Policy_|Differentially Private Policy Optimization in Linear MDPs with Adversarial Rewards]] · [link](https://arxiv.org/abs/2611.33469) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Deletion_You_Can_Check_Auditin|Deletion You Can Check: Auditing LLM Unlearning]] · [link](https://arxiv.org/abs/2611.33525) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Auditing_Post-Training_Unlearn|Auditing Post-Training Unlearning in Diffusion Language Models using Sparse Autoencoders]] · [link](https://arxiv.org/abs/2611.27652) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_SplitReAlign_Partition-Aware_R|SplitReAlign: Partition-Aware Representation Realignment for Split Federated Unlearning]] · [link](https://arxiv.org/abs/2611.25301) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_PriTabICL_Differentially_Priva|PriTabICL: Differentially Private Tabular In-Context Learning with Task-Aligned Cluster-Wise Synthesis]] · [link](https://arxiv.org/abs/2611.25073) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_MosaicLeaks_Privacy_Risks_in_Q|MosaicLeaks: Privacy Risks in Querying-in-the-Open for Deep Research Agents]] · [link](https://arxiv.org/abs/2605.30727) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-12-01_radar_Homomorphic_encrypted_Llama_31|Homomorphic encrypted Llama 3.1 8B at 1.7 tokens per second]] · [link](https://bel.belfortlabs.com/) · 📅 Mon, 30 Nov 2026 22:27:19 +0000