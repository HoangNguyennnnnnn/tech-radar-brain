---
aliases:
- good views
- bad views
- good-view JEPA
- bad-view JEPA
- next-token prediction là JEPA
source_count: 1
sources:
- 2026-12-18_arxiv_261039302_Proving_and_Improving_the_Plat
status: draft
summary: 'Phân loại cặp dương của JEPA: hai quan sát của cùng một cảnh (good view)
  vs hai bản làm hỏng của một quan sát (bad view); next-token prediction là bad-view
  JEPA'
tags:
- type/concept
type: concept
updated: '2026-12-18'
---

# Good-view và bad-view JEPA

Phân loại do Balestriero & LeCun ([[Định lý biểu diễn Platonic (Balestriero & LeCun)|arXiv 2610.39302]], 2026-10) đưa ra để giải thích khi nào các JEPA của những modality khác nhau học cùng một biểu diễn (xem [[Định lý biểu diễn Platonic (Balestriero & LeCun)]]). Điểm mấu chốt không phải kiến trúc hay quy mô mà là **cặp dương** (positive pair) — cặp đầu vào mà JEPA được bảo là "hai view của cùng một thứ".

## Định nghĩa
- **Good view**: hai *quan sát khác nhau* của cùng một trạng thái thế giới — hai ảnh của một cảnh, hai câu mô tả của cùng một ảnh, hai khung hình của một clip.
- **Bad view**: hai *bản làm hỏng* của một quan sát duy nhất — hai crop của một ảnh, hai lần che (mask) của một câu.

Mỗi quan sát mang một **nhiễu riêng của modality** (nuisance): chọn từ nào để viết caption, ảnh chụp từ góc nào. Bad view giữ lại nhiễu đó ở cả hai phía (hai đoạn của một caption chung cách dùng từ; hai crop chung góc chụp, ánh sáng), nên encoder phải dành một phần chiều embedding cho nhiễu — phần này không phép xoay nào căn chỉnh được với modality khác. Hai quan sát của một cảnh chỉ chung nhau cảnh, nên good-view JEPA không tốn chiều nào cho nhiễu (theo định lý ở mục 2.3 của bài).

Theo định nghĩa này, DINOv2 và các image JEPA huấn luyện bằng crop đều là bad-view JEPA.

## Next-token prediction là một bad-view JEPA
Bài chứng minh next-token prediction có dạng JEPA: cặp dương là **một đoạn đầu (prefix) và phần tiếp theo trong cùng một tài liệu**, còn số hạng chống sụp đổ là log-partition của softmax. Vì hai phần chung tác giả, văn phong, từ vựng, một phần năng lực mô hình đi vào việc học cách viết thay vì học thế giới. Ngoài ra các ngữ cảnh có cùng token tiếp theo trở thành "cặp dương ngầm" — view rất yếu, cần dữ liệu cực dày để nối các mô tả của cùng một cảnh. Bài gợi ý đây là lý do mô hình ngôn ngữ chỉ căn chỉnh với thị giác một phần, và chủ yếu nhờ quy mô.

## Bằng chứng thực nghiệm (cùng dữ liệu, cùng encoder)
- Flickr30k, image JEPA vs text encoder (1.000 cặp test): good-view JEPA mutual 10-NN .062, R@1 .044; bad-view JEPA .047 / .027; next-token .042 / .021; next-token huấn luyện trên **cặp caption của cùng ảnh** chỉ lên .043 / .023 — tức lợi ích đến từ *mục tiêu JEPA*, không chỉ từ thông tin "hai caption cùng một ảnh".
- Đo trực tiếp cơ chế nhiễu (k=32): cảnh giải thích ρ = .804 embedding của good-view JEPA, .655 của bad-view, .608 của next-token.
- MSR-VTT (video): good view ở cả hai phía cho mutual 10-NN .067, chỉ phía chữ .059, chỉ phía ảnh .043, không phía nào .039.
- Web text (Recap-DataComp, view = alt-text + hai recaption của mỗi ảnh): với cùng encoder 109M và cùng kho, good-view đạt .109 trên WIT sau 21,6M mẫu — mức next-token cần 900M mẫu (≈42 lần).

## Công thức thực hành bài khuyến nghị
Lấy view từ **các quan sát khác nhau** của cùng một trạng thái, **cắt ngắn (trim)** mỗi view (crop với ảnh) và che nhẹ, huấn luyện có gradient clipping. Thí nghiệm loại trừ: trimming là núm quan trọng nhất — dùng nguyên caption làm view mất ~1/4 độ căn chỉnh (R@1 .185 so với .246); masking, số view, batch, độ rộng, lịch học chỉ xê dịch ≤ .016. Không clipping thì 3/36 lượt với SIGReg mặc định sụp đổ đột ngột giữa epoch 20–60.

## Giới hạn
- Phân tích chỉ cho JEPA có predictor là hàm đồng nhất; JEPA dùng làm world model (predictor học được, có điều kiện hành động) không nằm trong phân tích.
- Lý thuyết giả định mỗi quan sát xác định trạng thái, trong khi một caption chỉ thấy một phần ảnh — điểm bị phản biện, xem [[Phản biện cặp cùng trạng thái cho định lý biểu diễn Platonic]].

## Liên quan
- [[Định lý biểu diễn Platonic (Balestriero & LeCun)]]
- [[Giả thuyết biểu diễn Platonic (PRH)]]