---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-23
---

# Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent]] · 2 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

Đánh giá độc lập cho thấy khoảng cách lớn giữa khả năng sửa lỗi đơn lẻ và khả năng tự xây dựng phần mềm phức tạp của [[AI Agent]]:
- **[[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent|ProgramBench Pro]] (Bài 8):** Khung đánh giá kiểm tra 11 mô hình frontier trên 37 ứng dụng thuộc 5 lĩnh vực (Full-stack web, Desktop media, Document, Terminal TUI, Browser front-end). Agents phải tự khám phá phần mềm qua giao diện hộp đen và dựng lại ứng dụng trong 8 giờ. Kết quả cho thấy mô hình hoàn toàn bế tắc trước các ứng dụng giao diện đồ họa (GUI) đòi hỏi tương tác thị giác phức tạp và bỏ sót nhiều biến thể hành vi ứng dụng.
- **QFEA-Bench (Bài 7):** Tập trung vào lĩnh vực phần mềm lượng tử, benchmark yêu cầu giữ nguyên ý nghĩa vật lý của các lượng tử qua các thành phần kho mã nguồn (Cross-component quantum semantic preservation). Phân tích 1.907 quan sát lỗi trên 280 test case cho thấy các agent thường thất bại ở việc triển khai hợp đồng giao diện (contract implementation) và không đáp ứng được logic ngữ cảnh ứng dụng lượng tử (Application Semantics).

---

## Nguồn (2)
- [[2026-12-23_radar_QFEA-Bench_Benchmarking_LLM-Ba|QFEA-Bench: Benchmarking LLM-Based Agents on Repo-Level Quantum Feature Implementation]] · [link](https://arxiv.org/abs/2612.33073) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_ProgramBench_Pro_Can_Coding_Ag|ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?]] · [link](https://arxiv.org/abs/2612.33947) · 📅 Tue, 22 Dec 2026 00:00:00 -0500