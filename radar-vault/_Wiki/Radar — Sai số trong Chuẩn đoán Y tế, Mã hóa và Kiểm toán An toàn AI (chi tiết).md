---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-05
---

# Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Sai số trong Chuẩn đoán Y tế, Mã hóa và Kiểm toán An toàn AI]] · 3 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Sự thiếu ổn định trong việc triển khai và kiểm thử AI đang đe dọa độ tin cậy của các hệ thống trong thực tế. Bài báo số 6 phân tích ứng dụng AI dự đoán sớm bệnh nhiễm trùng huyết dựa trên dữ liệu hồ sơ điện tử ([[Radar — Phương pháp trích xuất chứng cứ và tối ưu hóa LLM trong phân tích dữ liệu y tế|EHR]]). Nhóm tác giả chỉ ra rằng sự biến thiên trong cách cài đặt các hàm đo lường (như nghi ngờ nhiễm trùng SI, rối loạn chức năng cơ quan OD) của định nghĩa Sepsis-3 khiến dữ liệu nhãn bị sai lệch. Các mô hình học máy huấn luyện trên nhãn Sepsis-3 bị giảm tới 18 điểm AUROC và 13 điểm F1 khi so sánh với nhãn thực tế do bác sĩ chuyên khoa gán, cho thấy các công bố AI y tế hiện tại rất khó so sánh và thiếu độ chuẩn xác lâm sàng.

Trong mảng phát triển phần mềm, bài báo số 28 kiểm tra 15 chương trình do các coding agent tạo ra cho 7 bài toán tối ưu hóa chính xác. Mặc dù tất cả 15 chương trình đều vượt qua 100% tệp kiểm thử ẩn và nhận thưởng tối đa từ bộ xác thực, chúng đều cho kết quả sai trên các đầu vào hợp lệ khác. Phân tích chuyên sâu cho thấy 8 chương trình gặp lỗi nghiêm trọng trong việc biểu diễn, cập nhật hoặc lưu giữ trạng thái bộ nhớ (state defects). Cuối cùng, bài báo số 44 cảnh báo lỗ hổng trong quy trình kiểm toán an toàn AI bằng cách dò trạng thái ẩn (internal representation probing). Thử nghiệm trên các phiên bản Qwen3-8B với tiếng Hindi viết chữ Latinh (Romanized Hindi) chứng minh rằng các probe dùng để phát hiện "ý định ngầm" của mô hình thực chất chỉ nhận diện câu hỏi thay vì trạng thái tuân thủ, và đưa ra kết quả phân loại sai lệch tương tự ngay cả trên các yêu cầu hoàn toàn vô hại.

---

## Nguồn (3)
- [[2026-12-05_radar_Implementation_Variability_Mak|Implementation Variability Makes Sepsis-3 an Inconsistent Measuring Model for Early AI Prediction on Clinical Data]] · [link](https://arxiv.org/abs/2612.05538) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Diagnosing_State_Validity_in_A|Diagnosing State Validity in Agent-Generated Code]] · [link](https://arxiv.org/abs/2612.05893) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Beyond_Refusal_Auditing_Intern|Beyond Refusal: Auditing Internal Representations After Safety Fine-Tuning in Romanized Hindi]] · [link](https://arxiv.org/abs/2612.05012) · 📅 Fri, 04 Dec 2026 00:00:00 -0500