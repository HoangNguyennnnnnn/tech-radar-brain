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

# Bản địa hoá Tri thức Văn hoá Cho Mô hình Ngôn ngữ Nhỏ — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bản địa hoá Tri thức Văn hoá Cho Mô hình Ngôn ngữ Nhỏ]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Các mô hình ngôn ngữ mở thường được huấn luyện chủ yếu trên tiếng Anh, dẫn đến việc đưa ra các câu trả lời trôi chảy nhưng sai lệch về mặt văn hóa ở các quốc gia ít đại diện như Thổ Nhĩ Kỳ. Dự án **CulTURLU** giải quyết bài toán này bằng cách xây dựng bộ dữ liệu CulTURLU-Corpus được trích xuất từ Wikipedia, sách giáo khoa, tin tức và từ điển bản địa, kiểm chứng tự động qua mô hình thẩm định. 
Để ngăn chặn hiện tượng quên kiến thức cũ (catastrophic forgetting), nhóm nghiên cứu áp dụng quy trình 3 bước: kết hợp dữ liệu đa ngữ, chưng cất tri thức từ mô hình giáo viên lớn và hợp nhất trọng số (weight merging) với mô hình instruction-tuned gốc. Kết quả thu được giúp mô hình Gemma 4B cải thiện mạnh mẽ độ hiểu biết văn hóa bản địa (từ 0.528 lên 0.653) trong khi các kỹ năng theo dõi hướng dẫn và làm toán được khôi phục gần như hoàn toàn. Toàn bộ mô hình và dữ liệu đã được mở trên [[Hugging Face]].

---

## Nguồn (1)
- [[2026-12-18_radar_CulTURLU_Learning_Turkish_Cult|CulTURLU: Learning Turkish Culture, Keeping General Skills]] · [link](https://arxiv.org/abs/2612.25428) · 📅 Thu, 17 Dec 2026 00:00:00 -0500