---
source_count: 2
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-21
---

# Hạn chế và Rủi ro Nhận thức trong Mô hình AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạn chế và Rủi ro Nhận thức trong Mô hình AI]] · 2 nguồn · 🗓 2026-12-21

## Tổng hợp đầy đủ

Nghiên cứu mới công bố hai hạn chế kỹ thuật và [[Radar — Quản trị và an toàn AI|rủi ro]] quan trọng trong các mô hình AI hiện nay. 

Thứ nhất là [[Radar — Lỗ hổng và sự cố an ninh mạng — kernel Linux, 1Password, GL.iNet, Check Point|lỗ hổng]] lý thuyết trong hàm mất mát Soft-DTW – vốn được sử dụng phổ biến để xử lý bất đồng bộ thời gian trong dữ liệu chuỗi. Nghiên cứu chứng minh rằng dưới chi phí Euclidean bình phương tiêu chuẩn, Soft-DTW có thể thưởng cho các dự báo bị biến dạng tốt hơn một kết quả khớp hoàn hảo. Cụ thể, kết quả khớp hoàn hảo có thể bị coi là một điểm yên ngựa hoặc cực tiểu địa phương yếu, khiến các biến dạng nhỏ làm giảm loss hơn nữa. Trong các mạng thần kinh thử nghiệm, độ chính xác tái tạo hình ảnh/chuỗi tiếp tục suy giảm ngay cả khi loss huấn luyện vẫn giảm. Nghiên cứu đề xuất một hiệu chỉnh logarit phụ thuộc nhiệt độ để phục hồi tính nhất quán cho Soft-DTW.

Thứ hai là rủi ro bảo mật và độ tin cậy trong các mô hình thị giác-ngôn ngữ (VLM) gọi là "Cross-Modal Numerical Anchoring". Khi cho VLM xem một bức ảnh chứa chữ số hoàn toàn không liên quan (ví dụ: ảnh chụp màn hình chứa số nhà hay mã số) cùng với một câu hỏi định lượng, câu trả lời của VLM sẽ bị lệch hẳn về phía chữ số đó. Phân tích trên 6 VLM và 5 tập dữ liệu VQA cho thấy tỷ lệ lệch SDF lên tới 24%, đặc biệt nghiêm trọng khi mô hình thiếu tự tin vào câu trả lời. Việc làm mờ các pixel chữ số giúp mô hình khôi phục câu trả lời đúng, xác nhận đây là kênh gây lỗi trực tiếp. Nhóm nghiên cứu đề xuất phương pháp loại bỏ không gian con neo số liệu bằng phép chiếu vector ở bước can thiệp suy luận, giúp giảm 30% tác động neo số liệu trên [[Radar — Kỹ thuật FoRSE giảm ảo giác thời gian ở Video-LLM|LLaVA-OneVision]]-7B mà không làm suy giảm hiệu năng ở các tác vụ khác.

---

## Nguồn (2)
- [[2026-12-19_radar_Better_Than_a_Perfect_Match_Wh|Better Than a Perfect Match? When Soft-DTW Divergences Reward Distortion]] · [link](https://arxiv.org/abs/2612.28056) · 📅 Fri, 18 Dec 2026 00:00:00 -0500
- [[2026-12-19_radar_Anchored_by_an_Afterthought_Cr|Anchored by an Afterthought: Cross-Modal Numerical Anchoring in VLMs]] · [link](https://arxiv.org/abs/2612.28088) · 📅 Fri, 18 Dec 2026 00:00:00 -0500