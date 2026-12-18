---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-18
---

# Bộ Tiêu chí Đánh giá Trích dẫn ViOMuRe cho Tiếng Việt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ Tiêu chí Đánh giá Trích dẫn ViOMuRe cho Tiếng Việt]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Hệ thống hỏi đáp ngày càng tích hợp tính năng trích dẫn nguồn tài liệu tham khảo, nhưng thiếu các bộ công cụ kiểm tra xem từng câu phát ngôn có thực sự được hỗ trợ bởi câu được trích dẫn hay không, đặc biệt là trong ngôn ngữ tiếng Việt. **[[Radar — Bộ Tiêu chí Đánh giá Trích dẫn ViOMuRe cho Tiếng Việt|ViOMuRe]]** ra đời nhằm lấp khoảng trống này với 5,452 câu hỏi thuộc 6 lĩnh vực, đi kèm bằng chứng mức câu (sentence-level gold evidence) và hai kịch bản không có đáp án để kiểm tra tính tự giác từ chối của mô hình. 
Đánh giá thực nghiệm trên 13 mô hình ngôn ngữ lớn cho thấy một thực trạng: Điểm trích dẫn phụ thuộc rất lớn vào định dạng prompt và quy tắc trích dẫn được giao. Ở các mô hình chính xác nhất, việc thiếu trích dẫn từng câu thường chỉ là vấn đề trình bày (có thể khắc phục bằng câu lệnh bắt buộc trích dẫn từng câu), trong khi ở các mô hình kém hơn, đó là lỗi không có bằng chứng thực tế. Đáng chú ý, các LLM Verifier tự động hiện tại chưa đủ năng lực thay thế con người do thường xuyên bỏ qua các lỗi trích dẫn phức tạp yêu cầu tổng hợp thông tin từ nhiều đoạn văn khác nhau.

---

## Nguồn (1)
- [[2026-12-18_radar_Do_Language_Models_Cite_What_T|Do Language Models Cite What They Say? Evidence from ViOMuRe, a Vietnamese Benchmark for Citation-Grounded Question Answering]] · [link](https://arxiv.org/abs/2612.27085) · 📅 Thu, 17 Dec 2026 00:00:00 -0500