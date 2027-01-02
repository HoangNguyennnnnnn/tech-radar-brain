---
source_count: 7
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2027-01-02
---

# Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent]] · 7 nguồn · 🗓 2027-01-02

## Tổng hợp đầy đủ

Lĩnh vực [[AI Agent]] lập trình đang chuyển dịch mạnh mẽ từ việc sửa lỗi đơn thuần sang tái cấu trúc và xây dựng phần mềm toàn diện. Tuy nhiên, các đánh giá độc lập cho thấy vẫn còn khoảng cách lớn giữa khả năng sửa lỗi đơn lẻ và khả năng tự xây dựng phần mềm phức tạp của các Agent:

- **[[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent|ProgramBench Pro]] (Bài 8):** Khung đánh giá kiểm tra 11 mô hình frontier trên 37 ứng dụng thuộc 5 lĩnh vực (Full-stack web, Desktop media, Document, Terminal TUI, Browser front-end). Agents phải tự khám phá phần mềm qua giao diện hộp đen và dựng lại ứng dụng trong 8 giờ. Kết quả cho thấy mô hình hoàn toàn bế tắc trước các ứng dụng giao diện đồ họa (GUI) đòi hỏi tương tác thị giác phức tạp và bỏ sót nhiều biến thể hành vi ứng dụng.
- **QFEA-Bench (Bài 7):** Tập trung vào lĩnh vực phần mềm lượng tử, benchmark yêu cầu giữ nguyên ý nghĩa vật lý của các lượng tử qua các thành phần kho mã nguồn (Cross-component quantum semantic preservation). Phân tích 1.907 quan sát lỗi trên 280 test case cho thấy các agent thường thất bại ở việc triển khai hợp đồng giao diện (contract implementation) và không đáp ứng được logic ngữ cảnh ứng dụng lượng tử (Application Semantics).
- **Tái thiết từ hộp đen và video (webProgramBench & MontageBench):** [[Radar — Bộ benchmark đánh giá năng lực lập trình ứng dụng phức tạp của AI Agent|webProgramBench]] đánh giá 40 ứng dụng thực tế với 14.302 bài test tự động. Trong khi đó, MontageBench thách thức Agent xây dựng lại ứng dụng từ các clip quay màn hình; kết quả cho thấy các Agent hàng đầu chỉ đạt tối đa 37.6% TaskPass do khó phục hồi đầy đủ logic mô hình ẩn đằng sau giao diện.
- **Đánh giá mã công nghiệp (IndustryCode):** Đánh giá trên nhiều lĩnh vực (hàng không, hóa chất, tài chính) và ngôn ngữ (MATLAB, Python, C++, Stata). Mô hình hàng đầu Claude 4.7 Opus đạt độ chính xác 71.9% ở bài toán con và 48.9% ở bài toán chính.
- **Dịch ngược ngôn ngữ (LLM Loop):** Thử nghiệm cho thấy các mô hình như DeepSeek V4.1 Flash có thể thông qua lời gọi công cụ (tool call) và phản hồi lỗi vòng lặp để trích xuất chuỗi ký tự, ký hiệu từ tệp binary của trình biên dịch, từ đó hiểu cấu trúc và viết chương trình chạy được chỉ sau 5 phút.
- **Đánh giá tiến trình thực thi (Procedo):** Thay vì dùng hàm kiểm tra trạng thái cuối, Procedo học máy trạng thái tham chiếu từ các lượt chạy thành công để chấm điểm hiệu quả di chuyển và xác định mốc tiến độ của các lượt chạy thất bại.

## Nguồn (7)
- [[2027-01-02_radar_LLMs_can_reverse_engineer_and_|LLMs can reverse engineer and program novel languages via agent loops]] · [link](https://digestai.news/story/llms-can-reverse-engineer-and-program-novel-languages-via-agent-loops?utm_source=rss) · 📅 Fri, 01 Jan 2027 15:22:21 GMT
- [[2027-01-02_radar_IndustryCode_A_Benchmark_for_I|IndustryCode: A Benchmark for Industry Code Generation]] · [link](https://arxiv.org/abs/2604.02729) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_webProgramBench_Can_Coding_Age|webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?]] · [link](https://arxiv.org/abs/2612.44359) · 📅 2027-01-01T00:00:00.000Z
- [[2027-01-02_radar_Procedo_Learning_Process_Refer|Procedo: Learning Process References from Passing Runs to Evaluate Computer-Use Agents]] · [link](https://arxiv.org/abs/2612.50281) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2027-01-02_radar_MontageBench_Can_Agents_Recrea|MontageBench: Can Agents Recreate Applications from Screen Recordings Alone?]] · [link](https://arxiv.org/abs/2612.49163) · 📅 Fri, 01 Jan 2027 00:00:00 -0500
- [[2026-12-23_radar_QFEA-Bench_Benchmarking_LLM-Ba|QFEA-Bench: Benchmarking LLM-Based Agents on Repo-Level Quantum Feature Implementation]] · [link](https://arxiv.org/abs/2612.33073) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_ProgramBench_Pro_Can_Coding_Ag|ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications?]] · [link](https://arxiv.org/abs/2612.33947) · 📅 Tue, 22 Dec 2026 00:00:00 -0500