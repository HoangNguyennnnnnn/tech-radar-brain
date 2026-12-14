---
type: text-capture
created: 2026-12-14
tags:
- type/text-capture
status: draft
confidence: low
source: text:9d846c8aff16c4ba
wiki_status: ingested
ingested_at: '2026-12-14'
ingested_hash: 1214bfe212b650a7bfcf73a2464e54de7fdb39d6
---

# Mechanism-Aware Ensemble Conditioning for Data-Limited Emulation of Extreme Events (NeurIPS 2026 oral)

# Mechanism-Aware Ensemble Conditioning for Data-Limited Emulation of Extreme Events

- Venue: NeurIPS 2026 oral
- Authors: Isabella S Thiel, Juan M. Bello-Rivas, Yannis Kevrekidis, Themistoklis Sapsis
- OpenReview: https://openreview.net/forum?id=b0AOZbejEk
- PDF: https://openreview.net/pdf/f41b0bda133b4cde218c9cfc62029220ec456c0e.pdf
- Ghi chú: tóm tắt lại từ bản tóm lược Lacuna Research (https://lacuna.tiptreesystems.com/work/mechanism-aware-ensemble-conditioning-for-data-limited), chưa đọc toàn văn PDF.

## Ghi chú tóm lược (diễn đạt lại)
- Bài toán: học mô hình thay thế (surrogate/emulator) dự báo thống kê sự kiện cực đoan (sóng dữ, thời tiết cực đoan) khi chỉ có chuỗi dữ liệu độ phân giải cao ngắn, đắt; sự kiện hiếm gần như không có trong dữ liệu huấn luyện.
- Quan điểm: trong hệ hỗn loạn, cực đoan xảy ra khi hệ đi vào vùng bất ổn cục bộ của không gian pha, nơi nhiễu nhỏ khuếch đại nhanh theo hướng nhất định. Surrogate ML thường học phần "thân" phân phối và bỏ sót đuôi.
- Bối cảnh trước: phương pháp lai dùng mô hình vật lý thô, rẻ được "nudge" (kéo nhẹ) về dữ liệu thật để quỹ đạo khớp khi huấn luyện; nhưng chỉ dùng để căn quỹ đạo, bỏ qua hình học cục bộ quanh quỹ đạo.
- Phương pháp:
  - Cảm biến bất ổn: khi huấn luyện, chạy thêm ensemble nhỏ (M thành viên, ví dụ M=2) quỹ đạo nhiễu Brownian nhỏ của mô hình rẻ. Tác giả chứng minh ở chế độ nhiễu nhỏ, hiệp phương sai ensemble tiến hoá theo đúng toán tử tuyến tính hoá chi phối bất ổn thời gian hữu hạn → đầu dò không cần Jacobian, không xâm lấn (không cần adjoint hay sửa code simulator). Mục đích không phải lượng hoá bất định như EnKF.
  - Giao diện cắm thêm: nén độ trải ensemble trong cửa sổ thời gian ngắn thành thống kê gọn (mean, std theo tầng) → MLP nhỏ sinh tham số FiLM (γ, β) để scale/shift trạng thái ẩn của backbone thời gian có sẵn. Khi triển khai không cần ground truth hay nudging, chỉ chạy mô hình rẻ tự do.
- Dữ liệu: hệ ODE hỗn loạn 3D (T_train=150, T_test=500; đối chiếu với mode OTD thật; backbone transformer residual-attention); dòng quasi-geostrophic (QG) baroclinic hai lớp có địa hình đáy gây cực đoan cục bộ: ground truth lưới 128×128, mô hình rẻ lưới 24×24, T_train=50, backbone STORN.
- Kết quả: 3D: FiLM (M=2) giảm sai số tần suất vượt ngưỡng phân vị 99 (E99) 26,3% (0,0056 → 0,0041). QG: FiLM-STORN (T_train=50) log-L1 đuôi 11,970 → 8,2959, KL 0,07079 → 0,03646 so với STORN cùng dữ liệu; về hình học sự kiện cực đoan ngưỡng cao (diện tích vượt ngưỡng, tần suất) vượt cả STORN huấn luyện T_train=1000 (gấp 20 lần dữ liệu): sai số tần suất vượt ngưỡng trung bình 0,11726 → 0,07199.
- Hiểu biết: có "vùng Goldilocks" của biên độ nhiễu σ — quá nhỏ ensemble sụp về quỹ đạo gốc, quá lớn nhiễu lấn át động lực tuyến tính → chứng tỏ mạng khai thác hình học động lực thật chứ không phải chỉ điều chuẩn ngẫu nhiên.
- Hạn chế: giả định động lực trơn, tuyến tính hoá cục bộ, nhiễu nhỏ, có spectral gap; không bao shock, chuyển chế độ gián đoạn, hệ lai. Nếu mô hình thô đã khớp tốt thì ít lợi; dữ liệu quá ít thì đuôi tốt lên nhưng trung bình có thể chưa sửa đủ. Tốn thêm tính toán khi huấn luyện (M thành viên). Chỉ thử trên 2 benchmark tổng hợp có kiểm soát.