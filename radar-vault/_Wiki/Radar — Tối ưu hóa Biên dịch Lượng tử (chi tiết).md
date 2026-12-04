---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-detail]
updated: 2026-12-04
status: draft
source_count: 1
---

# Tối ưu hóa Biên dịch Lượng tử — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hóa Biên dịch Lượng tử]] · 1 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Việc giảm thiểu số lượng cổng T trong biên dịch mạch lượng tử Clifford+T là mắt xích quan trọng để kháng lỗi (fault-tolerant). Quá trình tối ưu T-count tương đương với việc giảm thứ hạng nhị phân đối xứng của 3-tensor đặc trưng $S(P)$ trong $F_2^{m \times m \times m}$. Các trình biên dịch hiện tại thường mắc kẹt ở các điểm cực tiểu cục bộ (local minima) khi số lượng biến $m$ lớn ($m=50\text{--}59$). Bài báo đề xuất phương pháp Large Neighborhood Search (LNS) bảo toàn đặc trưng chính xác, kết hợp: (i) nhân TODD nén xoay GL(m, F_2) với lấy mẫu coset đầy đủ, (ii) bước đi ngẫu nhiên TODD trung tính, và (iii) nhiễu 4-cube Reed-Muller RM(m-4, m) độc lập tuyến tính. Thử nghiệm trên 60 tensor (mở rộng lên tới $m \le 256$) chứng minh khả năng thoát cực tiểu cục bộ hiệu quả, cắt giảm thêm các cổng T redundant sau khi đã chạy qua các pipeline nén hiện đại nhất.

---

## Nguồn (1)
- [[2026-12-04_radar_Escaping_Local_Minima_in_T-Cou|Escaping Local Minima in T-Count Post-Optimization: Full-Signature TODD Nullspace Walks and Anchored Reed-Muller 4-Cube Search]] · [link](https://arxiv.org/abs/2612.03497) · 📅 Thu, 03 Dec 2026 00:00:00 -0500
