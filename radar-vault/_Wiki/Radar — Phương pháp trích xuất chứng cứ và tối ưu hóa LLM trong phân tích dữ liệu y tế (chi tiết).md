---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế]] · 6 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Nhóm các nghiên cứu tập trung tối ưu hóa và nâng cấp năng lực của LLM/[[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế|SLM]] trong ứng dụng y tế lâm sàng:

- **Tối ưu hóa ghi chú lâm sàng cho SLM:** Phương pháp chọn lọc chứng cứ theo bài toán giúp cắt giảm 63–91% độ dài ngữ cảnh ghi chú y khoa. Khi thử nghiệm trên các mô hình 4B SLM để dự báo tỷ lệ tử vong và tái nhập viện, việc thu gọn ngữ cảnh giúp giảm đáng kể bộ nhớ đỉnh (peak memory) và độ trễ tính toán.
- **Tận dụng hồ sơ bệnh nhân tương tự (Longitudinal EHRs):** Sử dụng các mô hình nền tảng tạo embedding truy xuất các bệnh nhân có nét tương đồng trong cơ sở dữ liệu MIMIC-IV v2.2. Khi cung cấp dữ liệu này cho Gemma-4 26B và Nemotron-3-Super 120B, chỉ số AUROC dự đoán việc nằm viện kéo dài (LongLOS) và chuyển khoa hồi sức (ICUTransfer) tăng vượt trội so với chỉ dùng dữ liệu của chính bệnh nhân đó.
- **Bộ nhớ kiểm soát bằng chứng EviMem:** EviMem phân tách việc tạo kinh nghiệm cấp ca bệnh với việc cấp phép tái sử dụng trên bệnh nhân khác. Các ghi nhớ chỉ được đưa vào ngân hàng "Active" khi đi qua bước kiểm duyệt thực nghiệm trên các ca bệnh độc lập, giúp agent tăng độ chính xác chẩn đoán từ 52.3% (với 250 ca) lên 57.2% (với 1,000 ca nguồn).
- **AgentTool RL:** Nhằm khắc phục hạn chế mô hình nhớ lầm tri thức, AgentTool RL cô lập khả năng recall (gợi nhớ) thành một công cụ độc lập. Thông qua học tăng cường (RL), mô hình Qwen3-8B và Qwen3.5-9B cải thiện độ chính xác trung bình trên 5 tập benchmark y tế lần lượt từ 66.2% -> 69.2% và 71.4% -> 73.8%.
- **Causal Health Agent & Đồ thị DRC-KG:** Causal Health Agent chuyển đổi các dữ liệu sinh lý bất thường từ smartwatch thành mô hình nguyên nhân-kết quả có độ trễ thời gian và đối soát chứng cứ y khoa. Trong khi đó, DRC-KG xây dựng đồ thị tri thức song ngữ (Trung-Anh) về bệnh sốt xuất huyết với 5,082,372 RDF triples, đạt độ chính xác mức dữ liệu 90.16% và hỗ trợ truy xuất theo ngữ cảnh bằng chứng.

---

## Nguồn (6)
- [[2026-12-19_radar_Mobilizing_Patient_Outcome_Ana|Mobilizing Patient Outcome Analysis by Small Language Models]] · [link](https://arxiv.org/abs/2612.27546) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Leveraging_Similar_Patient_Con|Leveraging Similar Patient Context from Longitudinal EHRs to Enhance LLM Clinical Prediction]] · [link](https://arxiv.org/abs/2612.27409) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Experience_Is_Not_Evidence_Tow|Experience Is Not Evidence: Toward Evidence-Governed Memory for Clinical Diagnostic Agents]] · [link](https://arxiv.org/abs/2612.27408) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Decoupling_Medical_LLM_Reasoni|Decoupling Medical LLM Reasoning with AgentTool Reinforcement Learning]] · [link](https://arxiv.org/abs/2612.27998) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Causal_Health_Agent_From_Weara|Causal Health Agent: From Wearable Sensor Anomalies to Evidence-Grounded Explanations]] · [link](https://arxiv.org/abs/2612.27764) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_An_evidence-traceable_knowledg|An evidence-traceable knowledge graph of dengue research cases]] · [link](https://arxiv.org/abs/2612.25748) · 📅 Thu, 17 Dec 2026 00:00:00 -0500