---
source_count: 8
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-04
---

# LLM trong tài chính, đấu giá quảng cáo và thẩm định doanh nghiệp — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — LLM trong tài chính, đấu giá quảng cáo và thẩm định doanh nghiệp]] · 8 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

7 bài arXiv về dùng LLM và agent trong tài chính, quảng cáo và thẩm định.

- Mô hình suy luận nhỏ (4–14B) mất giá trị ở đâu khi đặt giá thầu quảng cáo: ngân sách, đọc đường cong thắng hay suy luận (dữ liệu đóng phiên eBay)? [[2026-11-28_radar_Budget_Readout_or_Reasoning_Wh|nguồn]]
- [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|Kiểm toán]] 1.000 thương hiệu [[Radar — Cập nhật Thuật toán Tìm kiếm Google và Tỉ lệ Nhấp chuột của AI Overview|B2B]] SaaS: LLM nêu được tên thương hiệu chưa chắc phân loại đúng; [[Radar — Huấn luyện và Chạy mô hình AI cục bộ (Local LLM Training & Inference)|Gemma 4]] 12B không truy xuất chỉ gợi ra 510 thương hiệu (51%) từ prompt theo danh mục. [[2026-11-28_radar_Brand_Recall_and_Category_Accu|nguồn]]
- RL tự giám sát với mục tiêu cắt cho quản lý danh mục đầu tư có nhận biết [[Radar — Quản trị và an toàn AI|rủi ro]]. [[2026-11-27_radar_Self-supervised_Clipped-object|nguồn]]
- Tách lợi ích của số hoá và kiểm thử tất định khỏi đóng góp thật của agent LLM trong thẩm định mô hình ngân hàng — so với làm tay dễ gán nhầm công cho agent. [[2026-11-24_radar_Separating_Automation_Gains_fr|nguồn]]
- Kiểm toán thước đo FinReason Cup 2026 Task 3 (dữ liệu XBRL) bằng hệ luật tất định: phần lớn 'lỗi tính toán' bị chấm thực ra không phải lỗi số học. [[2026-11-24_radar_How_Much_of_a_Calculation-Erro|nguồn]]
- Công ty có làm đúng tuyên bố trong hồ sơ IPO? Benchmark Vision Follow-Through và pipeline agentic đối chiếu các tuyên bố hướng tới tương lai với thực tế sau đó. [[2026-11-24_radar_Do_Companies_Deliver_on_Their_|nguồn]]
- FinVeriQA: agent hỏi đáp nghiên cứu tài chính — định tuyến, truy xuất, dùng tool MCP và kiểm chứng bằng chứng có nguồn gốc; LLM viết phân tích trôi chảy nhưng tính sai tỉ lệ, nhớ giá cũ, gọi nhầm tool mà vẫn tự tin. [[2026-11-21_radar_FinVeriQA_Financial_Research_A|nguồn]]

**🔄 Bổ sung 2026-12-04:**
1 bài arXiv (3/12) về dùng biến do AI tạo trong nghiên cứu doanh nghiệp.

- Khi LLM biến hồ sơ doanh nghiệp, cuộc gọi kết quả [[Radar — Xu hướng đầu tư, kinh doanh và triển khai AI trong doanh nghiệp|kinh doanh]] và tin tức thành biến hồi quy, dự đoán đúng chưa đủ để suy luận đúng; mô phỏng 567.000 lần so sánh 16 cách hiệu chỉnh bằng nhãn người [[2026-12-03_radar_Valid_Inference_with_AI-Genera|nguồn]]

## Nguồn (8)
- [[2026-12-03_radar_Valid_Inference_with_AI-Genera|Valid Inference with AI-Generated Covariates in Clustered Business Panels: Informative Validation, Temporal Contamination and Stabilization]] · [link](https://arxiv.org/abs/2612.02996) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
- [[2026-11-28_radar_Budget_Readout_or_Reasoning_Wh|Budget, Readout or Reasoning? Where Small Reasoning Models Lose Value in Auction Bidding]] · [link](https://arxiv.org/abs/2611.34068) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-28_radar_Brand_Recall_and_Category_Accu|Brand Recall and Category Accuracy in Language Models: An Audit of 1,000 B2B SaaS Brands]] · [link](https://arxiv.org/abs/2611.33322) · 📅 Fri, 27 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Self-supervised_Clipped-object|Self-supervised Clipped-objective Reinforcement Leaning Framework for Risk-aware Portfolio Management]] · [link](https://arxiv.org/abs/2611.33652) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Separating_Automation_Gains_fr|Separating Automation Gains from Agent Contributions in AI-Assisted Model Validation]] · [link](https://arxiv.org/abs/2611.27094) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_How_Much_of_a_Calculation-Erro|How Much of a Calculation-Error Rate Is Not Arithmetic: Auditing the FinReason Cup 2026 Task 3 Metric with a Deterministic Rule System]] · [link](https://arxiv.org/abs/2611.27192) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-24_radar_Do_Companies_Deliver_on_Their_|Do Companies Deliver on Their IPO Claims?]] · [link](https://arxiv.org/abs/2611.27273) · 📅 Mon, 23 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_FinVeriQA_Financial_Research_A|FinVeriQA: Financial Research Agents for Question Answering: Routing, Retrieval, MCP Tool Use, and Provenance-Aware Evidence Verification]] · [link](https://arxiv.org/abs/2611.25071) · 📅 Fri, 20 Nov 2026 00:00:00 -0500