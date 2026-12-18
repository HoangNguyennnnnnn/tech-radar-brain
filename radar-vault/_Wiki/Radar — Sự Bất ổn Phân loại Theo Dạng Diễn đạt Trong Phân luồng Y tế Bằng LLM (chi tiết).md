---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-18
status: draft
source_count: 1
---

# Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sự Bất ổn Phân loại Theo Dạng Diễn đạt Trong Phân luồng Y tế Bằng LLM]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Sự bất ổn trong phản hồi trước các câu diễn đạt lại (paraphrase inconsistency) là rủi ro an toàn lớn khi đưa LLM vào phân luồng y tế cấp cứu. Nghiên cứu lần đầu tiên chiếu hiện tượng này lên không hình học đại diện nội tại của 4 mô hình LLM mở. 
Kết quả cho thấy sự không nhất quán không phải là lỗi ngẫu nhiên mà là thuộc tính không gian đại diện: các ca bệnh bị lật nhãn nằm rất gần ranh giới quyết định (class boundary), trong khi các ca bệnh ổn định nằm gần tâm điểm phân lớp (class centroid). Ở các ca bệnh ổn định, khoảng cách lề lớn cho phép các phép biến đổi từ ngữ di chuyển không gian đại diện mà không làm lật nhãn. Nghiên cứu khẳng định việc chỉ đánh giá trên một dạng câu hỏi đơn lẻ sẽ che giấu các nguy cơ rủi ro phân luồng sai trong môi trường y tế thực tế.

---

## Nguồn (1)
- [[2026-12-18_radar_Characterizing_Paraphrase_Inco|Characterizing Paraphrase Inconsistency through Representational Geometry in LLM-Based Clinical Triage]] · [link](https://arxiv.org/abs/2612.27016) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
