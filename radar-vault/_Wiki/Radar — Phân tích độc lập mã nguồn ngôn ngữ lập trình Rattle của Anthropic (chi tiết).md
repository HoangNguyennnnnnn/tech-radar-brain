---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-23
status: draft
source_count: 1
---

# Phân tích độc lập mã nguồn ngôn ngữ lập trình Rattle của Anthropic — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phân tích độc lập mã nguồn ngôn ngữ lập trình Rattle của Anthropic]] · 1 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Nhà nghiên cứu độc lập đã tiến hành phân tích pháp lý (forensic audit) trên tập dữ liệu 13,28 triệu dòng code (57.870 tệp) của ngôn ngữ lập trình Rattle do Anthropic mới công bố. Kết quả so sánh với 68 kho lưu trữ phần mềm cho thấy hơn 70% bộ mã thực chất là bản dịch, chuyển mã (port) hoặc viết lại từ các dự án mã nguồn mở và các hệ thống kiểm chứng chính thức Coq/Lean có sẵn.

Lượng mã nguồn thực sự mới do Anthropic tự phát triển chỉ chiếm khoảng 5,8%. Đáng chú ý, các công cụ kiểm tra trùng lặp văn bản chỉ phát hiện 0,003% tỷ lệ chép nguyên văn vì code đã được dịch lại ngôn ngữ, dù vẫn còn những trường hợp như 653/668 hằng số trong phần parser số thực khớp từng ký tự với một thư viện C++. Đơn vị kiểm toán kết luận Anthropic không vi phạm pháp luật vì các nguồn tham khảo đều sử dụng giấy phép mở (permissive licenses) và được trích dẫn đầy đủ.

---

## Nguồn (1)
- [[2026-12-23_radar_Audit_of_Anthropics_Rattle_lan|Audit of Anthropic's Rattle language suggests 70% open-source lineage and under 6% net-new code]] · [link](https://digestai.news/story/audit-of-anthropic-s-rattle-language-suggests-70-open-source-lineage-a?utm_source=rss) · 📅 Tue, 22 Dec 2026 17:56:45 GMT
