---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-04
---

# Chuẩn hóa Bộ Đánh giá (Benchmark) cho AI Agent và Mô hình Chuyên biệt — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chuẩn hóa Bộ Đánh giá (Benchmark) cho AI Agent và Mô hình Chuyên biệt]] · 6 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Nhằm giải quyết tình trạng các bảng xếp hạng AI bị sai lệch do mẫu thử nhỏ hoặc rò rỉ dữ liệu, RankCert ứng dụng phương pháp kiểm soát FDR để phân cấp mô hình. Công cụ này xác định chính xác khi nào sự chênh lệch điểm số là đáng tin cậy để đưa ra quyết định triển khai và khi nào cần từ chối xếp hạng do khoảng cách điểm quá hẹp.

ProgramGen giải quyết tình trạng thiếu môi trường huấn luyện cho coding agent bằng cách chuyển đổi kho lưu trữ mã nguồn thực tế thành bài tập lập trình xuôi/ngược. Chỉ với 2,585 quỹ đạo dữ liệu sinh ra từ ProgramGen, mô hình Qwen3.8-27B đã tăng tỷ lệ đạt từ 39.3% lên 46.6% trên NL2Repo và từ 76.5% lên 84.3% trên SWE-bench Pro V2 Hard.

Trong các lĩnh vực chuyên môn, PhiLiveBench đưa ra 261 tác vụ Quan sát Trái Đất sống động thông qua giao thức Model Context Protocol (MCP). Kết quả thử nghiệm trên 12 cấu hình mô hình (cao nhất là DeepSeek-V4-Flash-Vision-Exp đạt 0.856/2 điểm) chỉ ra rằng các LLM chuyên biệt EO không thực sự vượt trội và việc tuân thủ chuỗi gọi công cụ không đảm bảo đáp án chính xác. VerioBench đóng góp 290 trường hợp kiểm thử trong bioinformatics để đánh giá khả năng khôi phục quy trình xử lý Snakemake của agent. MedInstructBench cung cấp 1,974 cặp câu hỏi-video y khoa (và tập huấn luyện MedInstruct10K) để chuẩn hóa bài toán mô tả chi tiết các bước thủ tục y tế đa phương thức.

Cuối cùng, nghiên cứu nén benchmark LLM sử dụng thuật toán Tập độc lập cực đại (MIS) trên đồ thị tiệm cận prompt. Phương pháp này cho phép loại bỏ 64--82% lượng prompt thử nghiệm trên các bộ dữ liệu lớn ([[Radar — Tối ưu hóa phối hợp dữ liệu suy luận ReaDMi cho hậu huấn luyện LLM|GPQA]], MMLU-Pro...) mà vẫn duy trì hệ số tương quan xếp hạng Spearman $\rho = 0.97$--$0.98$.

---

## Nguồn (6)
- [[2026-12-04_radar_RankCert_Certifying_Close_Comp|RankCert: Certifying Close Comparisons in AI Leaderboards with FDR-Controlled Deployment Decisions]] · [link](https://arxiv.org/abs/2612.04061) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_ProgramGen_Scalable_Environmen|ProgramGen: Scalable Environment Construction for Long-Horizon Coding Agents]] · [link](https://arxiv.org/abs/2612.03336) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_PhiLiveBench_Benchmarking_LLMs|PhiLiveBench: Benchmarking LLMs in Agentic Frameworks for Earth Observation]] · [link](https://arxiv.org/abs/2612.03735) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_MedInstructBench_Vision-Audio-|MedInstructBench: Vision-Audio-Language Benchmark Towards Procedural Step Segmentation and Captioning in Medical Instructional Videos]] · [link](https://arxiv.org/abs/2612.03656) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Making_Scientific_Decisions_Ex|Making Scientific Decisions Explicit in Agent-Driven Bioinformatics]] · [link](https://arxiv.org/abs/2612.03627) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_LLM_Benchmark_Compression_via_|LLM Benchmark Compression via Maximum Independent Set Prompt Selection on Proximity Graphs]] · [link](https://arxiv.org/abs/2606.01400) · 📅 Thu, 03 Dec 2026 00:00:00 -0500