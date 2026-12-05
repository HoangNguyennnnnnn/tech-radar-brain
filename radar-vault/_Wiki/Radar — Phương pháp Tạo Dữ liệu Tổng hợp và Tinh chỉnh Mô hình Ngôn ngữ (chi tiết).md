---
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-05
---

# Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Phương pháp Tạo Dữ liệu Tổng hợp và Tinh chỉnh Mô hình Ngôn ngữ]] · 5 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

[[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|Dữ liệu tổng hợp]] đóng vai trò ngày càng quan trọng trong việc huấn luyện và tinh chỉnh các mô hình AI. Trong lĩnh vực nghiên cứu thị trường, MarketingSynth (bài 1) thiết lập quy trình dùng dữ liệu khảo sát thực tế (1.051 bản ghi) để căn chỉnh nhóm đối tượng giả lập dựa trên LLM. Việc bổ sung thuộc tính hành vi giúp chỉ số tương quan độ trung thực cá nhân tăng mạnh từ r = 0,067 lên r = 0,489, đồng thời mẫu nhỏ từ 25-200 người khảo sát đủ để hiệu chỉnh sai số ước tính của toàn bộ tập hợp. Trong mảng suy luận logic, bài báo số 5 phát hiện ra rằng việc thay thế 5-10% dữ liệu instruction tuning bằng các bài toán khấu trừ đa bước tạo tự động từ thuật toán thuần túy (không dùng LLM) giúp Qwen2.5-7B tăng 14 điểm chính xác trên ProofWriter, 6 điểm trên FOLIO và 7 điểm trên GPQA-Diamond.

Đối với dữ liệu tài chính phức tạp, HyFi-Flow (bài 8) giới thiệu cơ chế chú ý nhận biết phụ thuộc kết hợp với latent flow matching để sinh dữ liệu tổng hợp kết hợp giữa hồ sơ người dùng và chuỗi thời gian giao dịch. Kết quả thử nghiệm trên dữ liệu Home Credit, Fannie Mae và dữ liệu ngân hàng nội bộ chứng minh HyFi-Flow bảo toàn mối quan hệ cấu trúc tốt nhất. Trong tinh chỉnh đa ngôn ngữ, DataSmith (bài 31) trang bị cho mô hình giáo viên các công cụ truy cập web và cơ sở tri thức ngôn ngữ để thu thập thông tin trước khi sinh dữ liệu SFT, giúp các ngôn ngữ ít và trung bình tài nguyên cải thiện tới +5,5 điểm phần trăm so với mô hình gốc. Cuối cùng, đường ống DECoR (bài 33) ứng dụng học máy tăng cường để viết lại và bổ sung chú thích cấu trúc cho dữ liệu mã nguồn, tạo ra 52 tỷ token dữ liệu giàu chú thích, giúp mô hình 1B đạt hiệu suất cao vượt trội trên BigCodeBench với cùng ngân sách token.

---

## Nguồn (5)
- [[2026-12-05_radar_MarketingSynth_Grounding_and_C|MarketingSynth: Grounding and Calibrating Synthetic Audiences for Marketing Research]] · [link](https://arxiv.org/abs/2612.05544) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Lead_into_Gold_The_Surprising_|Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs]] · [link](https://arxiv.org/abs/2612.04365) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_HyFi-Flow_Dependency-Preservin|HyFi-Flow: Dependency-Preserving Latent Generation for Hybrid Financial Data Synthesis]] · [link](https://arxiv.org/abs/2612.05829) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_DataSmith_Synthesizing_Multili|DataSmith: Synthesizing Multilingual Instruction-Tuning Data with the Help of External Tools]] · [link](https://arxiv.org/abs/2612.04691) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_DECoR_Boosting_Coding_LLMs_Thr|DECoR: Boosting Coding LLMs Through Disciplined and Scalable Code Pre-Training Data Comment Rewriting]] · [link](https://arxiv.org/abs/2612.05203) · 📅 Fri, 04 Dec 2026 00:00:00 -0500