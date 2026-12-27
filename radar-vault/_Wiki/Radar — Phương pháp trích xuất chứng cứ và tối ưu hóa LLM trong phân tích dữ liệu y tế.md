---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
aliases:
- SLM
- EHR
- EviMem
- AgentTool RL
- Causal Health Agent
- DRC-KG
updated: '2026-12-27'
status: draft
source_count: 6
---

# Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế

> 🔬 Nghiên cứu · 6 nguồn · 🗓 🆕 Mới 2026-12-20

## Điểm chính

- Trích xuất chứng cứ nhận thức bài toán giúp mô hình ngôn ngữ nhỏ (SLM) cắt giảm 63–91% dung lượng ngữ cảnh ghi chú lâm sàng mà vẫn giữ nguyên độ chính xác dự báo.
- Kết hợp hồ sơ bệnh nhân tương tự từ dữ liệu bệnh án điện tử (EHR) giúp tăng điểm AUROC dự báo thời gian nằm viện lên 0.741 và chuyển ICU lên 0.831.
- Khung bộ nhớ EviMem giúp agent chẩn đoán lâm sàng tự cải thiện độ chính xác lên 61.87% bằng cách kiểm duyệt kinh nghiệm dựa trên bằng chứng thực nghiệm.
- AgentTool RL phân tách khả năng truy xuất ghi nhớ tham số thành công cụ độc lập, giúp tăng độ chính xác QA y tế từ 66.2% lên 69.2% (Qwen3-8B).
- Causal Health Agent kết nối các điểm bất thường từ cảm biến đồng hồ thông minh để đưa ra giải thích y khoa nguyên nhân-kết quả có bằng chứng chứng minh.
- DRC-KG xây dựng đồ thị tri thức 5.08 triệu triple đại diện cho 261 nghiên cứu bệnh sốt xuất huyết có khả năng truy xuất vết bằng chứng.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế (chi tiết)|Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế — chi tiết]]

## Nguồn (6)
- [[2026-12-19_radar_Mobilizing_Patient_Outcome_Ana|Mobilizing Patient Outcome Analysis by Small Language Models]] · [link](https://arxiv.org/abs/2612.27546) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Leveraging_Similar_Patient_Con|Leveraging Similar Patient Context from Longitudinal EHRs to Enhance LLM Clinical Prediction]] · [link](https://arxiv.org/abs/2612.27409) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Experience_Is_Not_Evidence_Tow|Experience Is Not Evidence: Toward Evidence-Governed Memory for Clinical Diagnostic Agents]] · [link](https://arxiv.org/abs/2612.27408) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Decoupling_Medical_LLM_Reasoni|Decoupling Medical LLM Reasoning with AgentTool Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.27998) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Causal_Health_Agent_From_Weara|Causal Health Agent: From Wearable Sensor Anomalies to Evidence-Grounded Explanations]] · [link](https://arxiv.org/abs/2612.27764) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_An_evidence-traceable_knowledg|An evidence-traceable knowledge graph of dengue research cases]] · [link](https://arxiv.org/abs/2612.25748) · 📅 Thu, 17 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Mô hình AI và bộ dữ liệu chuyên biệt cho Y tế, Sinh học và AAC]]
- [[Radar — Trích xuất Tri thức, Phân tích Ngôn ngữ và Ứng dụng AI Chuyên ngành]]
- [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán]]
- [[Radar — Agent và LLM y khoa — hỏi đáp, kỹ năng, an toàn và kiểm toán (chi tiết)]]
- [[Radar — Ứng dụng Mô hình Ngôn ngữ và Đánh giá AI trong Y tế]]