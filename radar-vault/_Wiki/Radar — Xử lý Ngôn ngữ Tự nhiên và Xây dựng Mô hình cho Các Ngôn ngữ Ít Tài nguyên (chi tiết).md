---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-05
status: draft
source_count: 4
---

# Xử lý Ngôn ngữ Tự nhiên và Xây dựng Mô hình cho Các Ngôn ngữ Ít Tài nguyên — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Xử lý Ngôn ngữ Tự nhiên và Xây dựng Mô hình cho Các Ngôn ngữ Ít Tài nguyên]] · 4 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Việc mở rộng năng lực của các mô hình ngôn ngữ sang các ngôn ngữ ít tài nguyên và các biến thể ngôn ngữ cộng đồng là một hướng nghiên cứu quan trọng. Bài báo số 3 nghiên cứu việc học ngôn ngữ nhóm (in-group language) thông qua hai phương pháp mô phỏng dựa trên hướng dẫn (instruction-based) và trò chơi ngôn ngữ (language game-based). Thử nghiệm suy luận ý nghĩa trên từ điển thực tế xác nhận việc fine-tune bằng dữ liệu mô phỏng giúp LLM hiểu sâu hơn các phát ngôn mới nổi trong các cộng đồng trực tuyến mà không tốn chi phí dán nhãn thủ công.

Tại Bồ Đào Nha và Brasil, mô hình Guará 0.8B (bài 12) được phát triển thông qua tiền huấn luyện tiếp nối và tinh chỉnh hướng dẫn từ Qwen3.5 0.8B Base (chứa 752 triệu tham số). Qua kiểm thử 44 tác vụ PoETa V2 và 9 tác vụ tiếng Bồ Đào Nha, Guará đạt điểm số cao nhất ở kỳ thi ENEM, OAB và bộ dữ liệu HateBR. Đối với tiếng Fongbe (bài 19), FonBench thiết lập bảng xếp hạng đánh giá 87 cấu hình từ 69 kho mô hình trên 6.382 câu nói. Kết quả cho thấy dữ liệu huấn luyện quyết định hiệu suất (mô hình tốt nhất đạt WER 13,59% trong khi mô hình không có dữ liệu nội vùng chỉ đạt 54,10%), đồng thời kích thước mô hình từ 300M đến 7B không có mối liên hệ với độ chính xác. Cuối cùng, bài báo số 30 giới thiệu LUNI, mô hình encoder cho tiếng Luxembourgish. Bằng cách đưa cả biến thể chính tả chuẩn và không chuẩn vào dữ liệu huấn luyện tokenizer và mô hình, LUNI đạt độ ổn định và căn chỉnh không gian nhúng cao hơn hẳn các mô hình trước đó.

---

## Nguồn (4)
- [[2026-12-05_radar_Learning_to_Understand_In-Grou|Learning to Understand In-Group Language through Simulation]] · [link](https://arxiv.org/abs/2612.05492) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Guara_08B_A_Small_Language_Mod|Guar\'a 0.8B: A Small Language Model for Brazilian Contexts]] · [link](https://arxiv.org/abs/2612.05680) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_FonBench_A_Tone-Aware_Benchmar|FonBench: A Tone-Aware Benchmark for Fongbe Speech Recognition]] · [link](https://arxiv.org/abs/2612.04743) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Data_Diversity_Matters_How_Var|Data Diversity Matters: How Varied Data Mixtures Lead to Robust Pretrained Language Models for Luxembourgish]] · [link](https://arxiv.org/abs/2612.04461) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
