---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Dự báo Phân phối Câu trả lời Khảo sát Quốc tế Bằng Cấu trúc Cây Ngữ nghĩa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Dự báo Phân phối Câu trả lời Khảo sát Quốc tế Bằng Cấu trúc Cây Ngữ nghĩa]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Các cuộc khảo sát giá trị quy mô lớn rất tốn kém và mất thời gian. Việc sử dụng LLM để dự báo trước phân phối câu trả lời của các nhóm dân cư giúp tối ưu hóa thiết kế khảo sát. Tuy nhiên, các kỹ thuật trước đây thường bỏ qua mối quan hệ ngữ nghĩa giữa các lựa chọn đáp án. 
**SemC2F (Semantic Coarse-to-Fine Framework)** khắc phục điều này bằng cách tự động nhóm các lựa chọn liên quan thành cấu trúc ngữ nghĩa phân cấp. Sau đó, mô hình trải qua hai bước tối ưu hóa loss: giai đoạn thô sử dụng khoảng cách Jensen-Shannon (JSD) và giai đoạn mịn sử dụng độ chênh lệch Kullback-Leibler (KL). Thử nghiệm trên dữ liệu 63 quốc gia cho thấy SemC2F đạt độ căn chỉnh phân phối vượt trội so với các phương pháp tinh chỉnh thông thường, trở thành công cụ hỗ trợ hiệu quả cho các nghiên cứu xã hội học.

---

## Nguồn (1)
- [[2026-12-18_radar_Hierarchical_Semantic_Distribu|Hierarchical Semantic Distribution Adaptation for Cross-National Survey Response Prediction]] · [link](https://arxiv.org/abs/2612.26457) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
