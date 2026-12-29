---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-29
status: draft
source_count: 1
---

# Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế của phương pháp gán quyền gán dữ liệu dựa trên độ dốc trong dự đoán]] · 1 nguồn · 🗓 2026-12-29

## Tổng hợp đầy đủ

Sắp xếp dữ liệu (Data curation) dựa trên độ gán quyền gradient (TRAK) vốn rất thành công trong xử lý ngôn ngữ tự nhiên và thị giác máy tính khi giúp loại bỏ các mẫu huấn luyện gây hại cho dự đoán. Nghiên cứu (arXiv:2612.30071v1) đã tiến hành kiểm chứng giả định này trong lĩnh vực sinh học phân tử, cụ thể là bài toán dự đoán thích nghi protein (protein fitness prediction) từ dữ liệu đột biến sâu (DMS).

Các tác giả tinh chỉnh mô hình ESM-2 và sử dụng phiên bản ESM-2 kết hợp LoRA làm mô hình đại diện để tính điểm gán quyền TRAK, sau đó loại bỏ các mẫu nguồn có điểm TRAK âm. Kết quả cho thấy phương pháp lọc dữ liệu toàn cục chỉ đạt kết quả tương đương với baseline dùng 100% dữ liệu (0,470 điểm Spearman), trong khi các công thức lọc tinh chỉnh riêng cho từng mục tiêu làm suy giảm hiệu năng. Nghiên cứu kết luận rằng các kỹ thuật gán quyền dựa trên độ dốc hiện tại chưa thể chuyển giao hiệu quả sang bài toán suy luận phức tạp giữa các chuỗi protein khác biệt.

---

## Nguồn (1)
- [[2026-12-22_radar_Attribution_Without_Action_Why|Attribution Without Action: Why Gradient-Based Data Curation Fails for Cross-Protein Fitness Prediction]] · [link](https://arxiv.org/abs/2612.30071) · 📅 Mon, 21 Dec 2026 00:00:00 -0500
