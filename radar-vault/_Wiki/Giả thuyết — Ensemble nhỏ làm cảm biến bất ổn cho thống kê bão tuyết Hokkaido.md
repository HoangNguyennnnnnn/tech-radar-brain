---
type: note
tags:
- type/conjecture
sources:
- 2026-12-14_Mechanism-Aware_Ensemble_Conditioning_fo
updated: '2026-12-18'
status: draft
source_count: 1
conjecture_id: "cj-60261c"
conjecture_pair: "Hạt giống: Thiên tai và thời tiết cực đoan (tuyết lớn, bão, động đất, lũ) cần phát hiện…||Mechanism-Aware Ensemble Conditioning (mô phỏng sự kiện cực đoan khi ít dữ liệu)"
conjecture_status: "đề-xuất"
triage: 0.597
scores: {"feasibility": 0.6, "testability": 0.5, "impact": 0.75, "evidence": 0.289, "novelty": 0.625, "momentum": 0.912}
elo: 984.0
matches: 3
---

# Giả thuyết — Ensemble nhỏ làm cảm biến bất ổn cho thống kê bão tuyết Hokkaido

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine từ một vấn đề × một năng lực mà vault chưa nối. Điểm sàng lọc
> 0.60; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Nếu thêm điều kiện ensemble theo cơ chế (2 thành viên nhiễu nhỏ của mô hình thô) vào một surrogate ML hạ quy mô lượng tuyết rơi cho Hokkaido, huấn luyện trên một đoạn ngắn dữ liệu độ phân giải cao, thì sai số tần suất vượt ngưỡng phân vị 99 của lượng tuyết ngày giảm ít nhất 20% so với cùng surrogate không có điều kiện đó.

## Vì sao có thể đúng
Bài gốc chứng minh độ trải của ensemble nhiễu nhỏ bám theo hướng hệ đang khuếch đại bất ổn; đưa tín hiệu này vào surrogate giúp nó thấy 'đuôi' mà dữ liệu ngắn hầu như không có (dòng QG: thắng cả bản được nhiều gấp 20 lần dữ liệu). Bão tuyết lớn là sự kiện đuôi đúng kiểu đó.

## Ai quan tâm
Đô thị và đơn vị dọn tuyết lập kế hoạch năng lực mùa đông; bảo hiểm; quản lý đường bộ.

## Bài thử nhỏ nhất
Dùng một mô hình khí quyển thô chạy được có bơm nhiễu (ví dụ WRF độ phân giải thấp lấy biên từ ERA5) làm mô hình rẻ, lượng tuyết AMeDAS/lưới JMA của 1–2 mùa đông làm dữ liệu cao phân giải; surrogate nhỏ; so có/không điều kiện ensemble trên các mùa đông giữ lại. Khoảng 3–4 tuần.

## Bỏ nếu
E99 không giảm ít nhất 10% trên mùa giữ lại, hoặc lợi ích biến mất khi tắt nhiễu (tức chỉ là hiệu ứng điều chuẩn) → bỏ.

## Giả định
- Động lực tuyết rơi đủ 'trơn' cho giả định tuyến tính hoá cục bộ (bài gốc nói không bao chuyển chế độ đột ngột)
- Học thống kê cực đoan, không dự báo ngày cụ thể
- Bài gốc mới thử 2 benchmark tổng hợp

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: ước lượng đúng tần suất ngày tuyết cực lớn khi chuỗi dữ liệu ngắn
- Cơ chế: FiLM điều kiện bằng thống kê độ trải ensemble
- Cách đo: E99 (sai số tần suất vượt phân vị 99), KL phần đuôi

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ❌ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ❌ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 0.60 | code từ checklist |
| Kiểm chứng được | 0.50 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.29 | code: số nguồn |
| Độ mới × phạm vi | 0.62 | LLM, trọng số thấp |
| Độ nóng | 0.91 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (seed): Hạt giống: Thiên tai và thời tiết cực đoan (tuyết lớn, bão, động đất, lũ) cần phát hiện…
  - Thiên tai và thời tiết cực đoan (tuyết lớn, bão, động đất, lũ) cần phát hiện, cảnh báo và phản ứng sớm
- **Năng lực** (concept): [[Mechanism-Aware Ensemble Conditioning (mô phỏng sự kiện cực đoan khi ít dữ liệu)]]
  - Muốn có **surrogate** (mô hình ML thay simulator đắt) dự báo đúng **thống kê sự kiện cực đoan** — sóng dữ, thời tiết cực đoan — nhưng chỉ có **một đoạn dữ liệu độ phân giải cao ngắn**. Sự kiện hiếm gần như không xuất hiện → surrogate học tốt phần "bình thường", **bỏ sót đuôi phân phối**.
- **Cầu nối**: thời tiết cực đoan
- **Đã có người làm?** OpenReview b0AOZbejEk (bài gốc, chưa có dữ liệu quan trắc thật)
