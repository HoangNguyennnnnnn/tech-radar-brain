---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-27
status: draft
source_count: 1
---

# MarketChartBench: Thử nghiệm trích xuất số liệu từ báo cáo thị trường — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — MarketChartBench- Thử nghiệm trích xuất số liệu từ báo cáo thị trường]] · 1 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

MarketChartBench được thiết kế để phân định rõ giữa việc "tìm thấy một con số" và việc "trích xuất trọn vẹn một khẳng định số liệu" (bao gồm quy mô, đơn vị, mốc thời gian, bộ định tính). Mặc dù các mô hình đa phương thức tiên tiến định vị được 98% con số trên trang báo cáo, chất lượng trích xuất bản ghi đầy đủ lại sụt giảm mạnh.

Nguyên nhân cốt lõi khiến các mô hình thất bại đến từ việc xác định sai hoặc bỏ sót mốc thời gian (chiếm 77% tổng số lỗi). Thử nghiệm cho thấy việc đưa dữ liệu qua Cloud OCR rồi mới cấp văn bản cho LLM thậm chí làm giảm số bản ghi hoàn chỉnh so với việc để mô hình đa phương thức đọc trực tiếp ảnh của trang báo cáo. Kết quả này chỉ ra rủi ro lớn khi đưa LLM vào các luồng tự động hóa phân tích tài chính đòi hỏi độ chính xác tuyệt đối.

---

## Nguồn (1)
- [[2026-12-23_radar_MarketChartBench_Evaluating_Co|MarketChartBench: Evaluating Complete Numerical Claim Extraction from Market Reports]] · [link](https://arxiv.org/abs/2612.32316) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
