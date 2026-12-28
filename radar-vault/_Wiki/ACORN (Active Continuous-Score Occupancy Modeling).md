---
aliases:
- ACORN
- Active Continuous-Score Occupancy Modeling
- Targeted Review for AI-Assisted Biodiversity Surveys
source_count: 1
sources:
- 2026-09-24_radar_Targeted_Review_for_AI-Assiste
status: draft
summary: Phương pháp chọn mẫu cho chuyên gia duyệt khi AI gán nhãn dữ liệu sinh thái,
  tối ưu kết luận khoa học thay vì độ chính xác bộ phân loại (Best Paper NeurIPS 2026)
tags:
- type/concept
type: concept
updated: '2026-12-14'
---

# ACORN (Active Continuous-Score Occupancy Modeling)

> 🏆 **Best Paper — Main Track, NeurIPS 2026** · Paper: *Targeted Review for AI-Assisted Biodiversity Surveys: Active Continuous-Score Occupancy Modeling* · Timm Haucke, Lauren Harrell, Justin Kay, Mary Clapp, Sara Beery (MIT, Google Research, The Institute for Bird Populations) · arXiv [2609.25657](https://arxiv.org/abs/2609.25657) · Code: [timmh/acorn](https://github.com/timmh/acorn)

## Vấn đề

Camera bẫy ảnh (camera trap) và máy ghi âm thụ động trong rừng thu dữ liệu nhiều tới mức người không duyệt tay nổi. AI (vd SpeciesNet cho ảnh, Perch v2 cho âm thanh) gán nhãn loài nhanh hơn chuyên gia rất nhiều, nhưng **không bao giờ đúng 100%**. Mục tiêu cuối của nhà sinh thái không phải "nhận đúng từng ảnh" mà là **kết luận cấp quần thể**: loài có mặt ở điểm nào, khả năng bị phát hiện phụ thuộc điều kiện gì, yếu tố môi trường nào làm loài hay xuất hiện. Chỉ một lần bỏ sót hay một báo nhầm ở đúng chỗ/đúng lúc cũng có thể làm lệch kết luận → nhà sinh thái vẫn duyệt tay phần lớn dữ liệu, rất tốn thời gian.

Câu hỏi của paper: **với ngân sách duyệt có hạn, nên đưa chuyên gia kiểm tra mẫu nào trước, và khi nào thì dừng?**

## Ý tưởng — 3 mảnh ghép

```
ảnh / âm thanh ──► bộ phân loại ML ──► điểm số liên tục (score)
                                          │
                                          ▼
                 ┌──────────────────────────────────────────┐
                 │ 1) Mô hình chiếm cứ "tách rời" (decoupled │
                 │    continuous-score occupancy model)      │◄── nhãn chuyên gia đã duyệt
                 └───────────────┬──────────────────────────┘
                                 ▼
                 2) Target EIG: chấm mỗi mẫu chưa duyệt theo mức nó sẽ
                    làm GIẢM BẤT ĐỊNH của KẾT LUẬN SINH THÁI
                                 ▼
                 chọn m mẫu điểm cao nhất → chuyên gia duyệt → fit lại → lặp
                                 ▼
                 3) Tiêu chí dừng: khi duyệt thêm không còn đổi kết luận
```

1. **Mô hình sinh thái.** Dựa trên [[Mô hình chiếm cứ loài (Occupancy modeling)]]. Điểm ML được mô hình hoá bằng hai phân phối Normal theo lớp (phát hiện / không phát hiện), đổi thành log Bayes factor rồi cộng vào log-odds phát hiện của mẫu chưa duyệt; mẫu đã duyệt dùng nhãn chuyên gia. Khác mô hình "joint" trước đó (Rhinehart et al.): phần hiệu chuẩn điểm chỉ học từ điểm + nhãn đã duyệt, thông tin chỉ chảy một chiều sang mô hình chiếm cứ — tránh vòng phản hồi sai khi mô hình điểm bị đặc tả sai.
2. **Chính sách duyệt [[Target EIG (Expected Information Gain hướng mục tiêu)]].** Mục tiêu φ gồm xác suất chiếm cứ từng điểm khảo sát và các hệ số hồi quy chiếm cứ/phát hiện. Ước lượng bằng mẫu hậu nghiệm + xấp xỉ Gaussian + chiếu PCA, không cần fit lại mô hình cho từng ứng viên. Khởi động bằng vài lô max-score cho tới khi có ít nhất một nhãn dương.
3. **Tiêu chí dừng.** So 3 cách: chẩn đoán [[Radar — Phương pháp lấy mẫu SPIFFY-MCMC cho mô hình xác suất phức tạp|MCMC]] R̂, ngưỡng "lợi ích kỳ vọng" còn lại, ngưỡng "độ dịch chuyển hậu nghiệm". Tác giả nhấn mạnh dừng là **bài toán ra quyết định**, không phải chẩn đoán hội tụ: R̂ thấp chỉ cho biết mô hình dùng được, chưa chứng tỏ duyệt thêm hết đổi kết luận. Ngưỡng bảo thủ tốn thêm duyệt nhưng ít hối tiếc; ngưỡng mạnh tay tiết kiệm nhưng dừng trước khi hệ số ổn định; mỗi loài có thể dừng ở số lượt khác nhau.

## Thí nghiệm

| | Âm thanh | Camera trap |
|---|---|---|
| Dữ liệu | soundscape rừng + Perch v2 | iWildCam 2022 + SpeciesNet |
| Quy mô | 50 loài chim, 104 điểm ghi, 1.302 bản ghi, 8.962 phát hiện dương | 25 loài, 44.231 mẫu, 4.622 dương |
| Lô duyệt mỗi bước | m = 5 | m = 25 |

- **Chuẩn so sánh ("oracle")**: mô hình chiếm cứ fit trên **toàn bộ nhãn thật**.
- **4 thước đo đồng thuận với oracle**: độ khớp xác suất chiếm cứ từng điểm; tương quan thứ hạng điểm (Spearman — quan trọng cho chọn khu ưu tiên bảo tồn); tỷ lệ hệ số chiếm cứ có cùng kết luận (+/−/không rõ); tỷ lệ hệ số phát hiện cùng kết luận.
- **Baseline chính sách**: Random, Max-[[Radar — Các giải pháp bảo vệ LLM trước nguy cơ chắt lọc dữ liệu và đầu độc dữ liệu|score]] (chọn điểm ML cao nhất — cách ngành sinh thái hay dùng), [[Radar — Hạ tầng phần cứng và tối ưu hóa cho AI|PPU]] (độ [[Radar — Phương pháp đánh giá AI — LLM-as-judge, mô phỏng người dùng, đánh giá thưa|bất định]] dự đoán), BALD.

## Kết quả

- **Dùng điểm ML ngay cả khi chưa duyệt gì**: độ đồng thuận trung bình tăng 0,434 → 0,693 (âm thanh) và 0,232 → 0,623 (camera trap) so với mô hình chỉ dùng nhãn đã duyệt.
- **[[Target EIG (Expected Information Gain hướng mục tiêu)|Target EIG]] hội tụ nhanh nhất ở ngân sách thấp và vừa.** [[Target EIG (Expected Information Gain hướng mục tiêu)|BALD]] yếu hơn vì ưu tiên nhãn "khó đoán" nhưng không giúp kết luận sinh thái; Max-score là baseline mạnh nhưng chọn trùng lặp nên chỉ đuổi kịp ở ngân sách lớn.
- **Số lượt duyệt để đạt cả 4 ngưỡng**: ACORN ~75 lượt/loài (âm thanh) và ~50 (camera trap), so với 175 và 125 của max-score → tiết kiệm 100 lượt (~16,7 giờ) và 75 lượt (~5,3 giờ) mỗi loài.
- **Chất lượng bộ phân loại**: bộ phân loại tốt hơn chỉ giúp vừa phải ở thời điểm chưa duyệt; sau khi duyệt theo Target EIG, độ đồng thuận cao **bất kể** bộ phân loại tốt hay kém.
- **Chi phí tính toán**: mỗi vòng ~15–19 giây (fit MCMC chiếm phần lớn); ~2 giờ/loài trên CPU 16 nhân, 32 GB RAM, **không cần GPU**.

## Giới hạn (tác giả nêu)

- Chỉ mô hình **một loài, một mùa**; chưa có mô hình nhiều loài và hiệu ứng ngẫu nhiên không gian.
- Chính sách tham lam theo lô, tiện ích xấp xỉ → không đảm bảo tối ưu toàn cục; bằng chứng hiện là thực nghiệm, chưa có đảm bảo [[Radar — Phương pháp học tăng cường — an toàn khi triển khai, bất định, lý thuyết hội tụ|hội tụ]].
- Bỏ đuôi loài rất hiếm (khó mô hình ngay cả khi đủ nhãn).
- Chưa trả lời: nên dùng nhãn duyệt để [[Radar — Hạ tầng huấn luyện — dự đoán thời gian job, nút cổ chai rollout RL|fine-tune]] bộ phân loại hay để cấp bằng chứng cho mô hình phía sau.

## Thông điệp chung

Khi AI [[Radar — Dữ liệu huấn luyện — chọn bằng mô hình proxy, prompt tổng hợp, gán nhãn có AI|gán nhãn]] dữ liệu khoa học, công sức chuyên gia nên được phân bổ theo **kết luận cuối cùng cần trả lời**, không theo độ chính xác của bộ phân loại. Đây là một ví dụ cụ thể của hướng [[Suy luận khoa học có ML trợ giúp (ML-assisted inference)]].

## Liên quan
- [[Mô hình chiếm cứ loài (Occupancy modeling)]] · [[Target EIG (Expected Information Gain hướng mục tiêu)]] · [[Suy luận khoa học có ML trợ giúp (ML-assisted inference)]]
- Cùng nhóm Sara Beery (MIT) tại NeurIPS 2026: [[MoveBench (benchmark dự báo di chuyển động vật hoang dã)|MOVEBENCH]] (Best Paper track Evaluations & Datasets).