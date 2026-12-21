---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-20
---

# Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ]] · 2 nguồn · 🗓 2026-12-20

## Tổng hợp đầy đủ

Các nghiên cứu tập trung vào việc xử lý âm thanh trực tiếp và nâng cao năng lực nhận dạng tiếng nói cho các [[Radar — LLM đa ngôn ngữ — ngôn ngữ ít tài nguyên, dịch máy, an toàn xuyên ngôn ngữ|ngôn ngữ ít tài nguyên]]:

- **Benchmark quyết định từ âm thanh cuộc gọi (DECIDE):** Phần lớn các hệ thống Voice AI hiện nay hoạt động theo dạng nối tầng (cascaded): mô hình [[Radar — AI giọng nói — nhận dạng đa ngôn ngữ, đánh giá thực thể, agent giọng nói|ASR]] chuyển âm thanh thành văn bản, sau đó LLM mới đưa ra quyết định. Quy trình này làm mất hoàn toàn các chỉ dấu ngữ âm, ngữ điệu (prosodic cues) và làm tăng độ trễ/chi phí. Tập benchmark DECIDE sử dụng 4,867 câu hỏi trích từ 570 cuộc gọi thoại thực tế trong các ngành ngân hàng, tài chính, y tế để đánh giá năng lực của các mô hình quyết định trực tiếp từ âm thanh ([[Radar — Đánh giá mô hình AI xử lý âm thanh và tiếng nói theo phương ngữ|Audio Decision Models]]) về các bài toán: định tuyến ý định, chọn công cụ, cắt lượt lời và thuộc tính giọng nói.
- **Nhận dạng tiếng Tamil Sri Lanka theo phương ngữ:** Tiếng Tamil Sri Lanka là một biến thể ít tài nguyên với sự phân hóa rõ rệt giữa các vùng miền. Bài báo xây dựng tập dữ liệu chuẩn hóa gồm 2,800 từ phát âm độc lập từ 140 người nói đại diện cho 4 nhóm phương ngữ (Colombo, Jaffna, Upcountry, Muslim Tamil). Kết quả tinh chỉnh 5 mô hình ASR đa ngôn ngữ cho thấy Whisper-Medium đạt chỉ số lỗi ký tự (CER) thấp nhất, đồng thời mức độ biến động lỗi theo phương ngữ cao hơn rõ rệt so với biến động theo giới tính.

---

## Nguồn (2)
- [[2026-12-19_radar_DECIDE_Benchmark_Decision_Eval|DECIDE Benchmark: Decision Evaluation in Calls]] · [link](https://arxiv.org/abs/2612.28106) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_A_Controlled_Dialect-Aware_Ben|A Controlled Dialect-Aware Benchmark for Sri Lankan Tamil Low-Resource ASR]] · [link](https://arxiv.org/abs/2612.26525) · 📅 Thu, 17 Dec 2026 00:00:00 -0500