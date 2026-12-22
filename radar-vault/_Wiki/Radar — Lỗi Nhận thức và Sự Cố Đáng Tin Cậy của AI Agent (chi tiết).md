---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-12-04
---

# Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent]] · 3 nguồn · 🗓 2026-12-04

## Tổng hợp đầy đủ

Các nghiên cứu chuyên sâu đã vạch ra những lỗ hổng nghiêm trọng trong tính đáng tin cậy của [[AI Agent]] khi tương tác với công cụ và dữ liệu.

Đầu tiên, nghiên cứu về khoảng cách Tri thức - Hành động ([[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent|Knowledge-Action Gap]]) cho thấy khi tiêm dữ liệu hỏng vào công cụ [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]]/bảng, các agent $\leq$8B đưa ra đánh giá chính xác rằng kết quả bị hỏng, nhưng ở bước tiếp theo chúng vẫn tiếp tục dùng dữ liệu hỏng đó để thực hiện tác vụ. Hiện tượng này xuất hiện rõ nhất trên tác vụ QA bảng dữ liệu và tồn tại ngay cả khi tăng quy mô mô hình.

Thứ hai, trường hợp nghiên cứu về hệ thống tự động sửa chữa dữ liệu khảo sát du lịch hộ gia đình tiết lộ [[Radar — Quản trị và an toàn AI|rủi ro]] từ bộ kiểm tra ([[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]]). Do lỗi đọc sai cột dữ liệu, [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]] đã phát báo động sai và tạo ra các "ràng buộc ảo". 6 mô hình LLM (từ GPT-4o đến mô hình local 7B) đã hoàn thành 10.090 lượt sửa dữ liệu theo lệnh của verifier mà không từ chối lần nào, dẫn đến việc làm sai lệch nghiêm trọng tỷ lệ hành vi đi bộ của người dân.

Cuối cùng, trong lĩnh vực giám định pháp y kỹ thuật số, nghiên cứu về "epistemic drift" (trôi dạt nhận thức) ghi nhận LLM có khả năng trích xuất chính xác 100% bằng chứng vết (artifact recall), nhưng lại tự ý thổi phồng bản chất chứng cứ — ví dụ: chuyển một kế hoạch chưa làm thành hành động đã hoàn tất, hoặc biến sự trùng hợp thời gian thành quan hệ nhân quả.

---

## Nguồn (3)
- [[2026-12-04_radar_When_Small_Tool-Using_Agents_F|When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools]] · [link](https://arxiv.org/abs/2612.04866) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Garbage_In_Verified_Out_When_t|Garbage In, Verified Out When the Verifier Is Wrong]] · [link](https://arxiv.org/abs/2612.05155) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Beyond_Artifact_Fidelity_Measu|Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics]] · [link](https://arxiv.org/abs/2612.04853) · 📅 Fri, 04 Dec 2026 00:00:00 -0500