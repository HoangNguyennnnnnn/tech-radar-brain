---
aliases:
- Target EIG
- Expected Information Gain
- EIG
- Bayesian experimental design
- BALD
source_count: 1
sources:
- 2026-09-24_radar_Targeted_Review_for_AI-Assiste
status: draft
summary: Tiêu chí chọn dữ liệu cần gán nhãn theo mức giảm bất định của đại lượng mục
  tiêu (Bayesian experimental design); so sánh với BALD, PPU, max-score
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# Target EIG (Expected Information Gain hướng mục tiêu)

## Bối cảnh: Bayesian experimental design

Bayesian experimental design chọn thí nghiệm/phép đo/nhãn tiếp theo sao cho **tối đa lợi ích kỳ vọng** dưới hậu nghiệm hiện tại. Dạng kinh điển dùng lợi ích là **expected information gain (EIG)** = lượng entropy hậu nghiệm kỳ vọng giảm đi sau khi biết kết quả. Lý thuyết cổ điển phân biệt lợi ích hướng **tham số**, hướng **dự đoán** và hướng **quyết định** — khác biệt này quan trọng khi thứ cần biết không phải độ chính xác bộ phân loại mà là một đại lượng khoa học.

## Target EIG

Trong [[ACORN (Active Continuous-Score Occupancy Modeling)]], mỗi "thí nghiệm" là nhờ chuyên gia xác minh một mẫu (replicate) đã có điểm ML; kết quả là nhãn nhị phân có/không phát hiện. Target EIG chấm điểm mẫu a:

$\mathrm{TargetEIG}(a)=H[p(\phi\mid\mathcal{D}^{(t)})]-\mathbb{E}_{f_a}\big[H[p(\phi\mid\mathcal{D}^{(t)},f_a)]\big]$

- φ = **đại lượng mục tiêu**: xác suất chiếm cứ từng điểm + hệ số hồi quy chiếm cứ và phát hiện (xem [[Mô hình chiếm cứ loài (Occupancy modeling)]]).
- Tính xấp xỉ: dùng các mẫu hậu nghiệm có sẵn, cân lại trọng số theo hai kết quả giả định (dương/âm) thay vì fit lại mô hình cho từng ứng viên; entropy ước lượng bằng xấp xỉ Gaussian sau khi chuẩn hoá và chiếu PCA về ít chiều.
- Chính sách tham lam theo lô (greedy, batched) → không đảm bảo tối ưu toàn cục trên một ngân sách hữu hạn.

## So với các tiêu chí khác

```
                     hỏi câu gì khi chọn mẫu?
Random       : (không hỏi) bốc ngẫu nhiên
Max-score    : "mẫu nào AI chắc là CÓ loài nhất?"      ← hay dùng vì mẫu dương hiếm, quý
PPU          : "nhãn mẫu nào khó đoán nhất?"            H[p(f_a|D)]
BALD         : "nhãn nào vừa khó đoán vừa giúp hiểu MÔ HÌNH?"   I(f_a; θ | D)
Target EIG   : "nhãn nào giúp chốt KẾT LUẬN KHOA HỌC nhất?"     giảm H[φ]
```

| Tiêu chí | Ưu | Nhược (theo kết quả ACORN) |
|---|---|---|
| Max-score | đơn giản, baseline mạnh | chọn trùng lặp → chỉ đuổi kịp ở ngân sách lớn |
| PPU | rẻ | không hỏi sự mơ hồ đó có ích cho hậu nghiệm không |
| BALD | không cần ước lượng hậu nghiệm cho từng ứng viên | ưu tiên nhãn khó đoán nhưng có thể vô ích cho kết luận sinh thái |
| Target EIG | hội tụ nhanh nhất ở ngân sách thấp–vừa | tốn tính toán hơn; cần định nghĩa rõ φ |

Kết quả cụ thể: để đạt cả 4 ngưỡng đồng thuận, Target EIG cần ~75 lượt duyệt/loài (âm thanh) và ~50 (camera trap) so với 175 và 125 của max-score.

## Khác "active learning" thông thường

Active learning chọn nhãn để **mô hình phân loại** học tốt hơn. Target EIG chọn nhãn để **câu trả lời cuối cùng** (ở đây là kết luận sinh thái) bớt bất định — nhãn được lấy **cố ý không đại diện**. Ý tưởng tổng quát áp dụng được cho mọi quy trình "AI [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] → thống kê → kết luận", không riêng sinh thái.

## Liên quan
- [[ACORN (Active Continuous-Score Occupancy Modeling)]] · [[Suy luận khoa học có ML trợ giúp (ML-assisted inference)]]