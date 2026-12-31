---
type: note
aliases:
- Knowledge-Action Gap
- Verifier Defect
- Epistemic Drift
- Digital Forensics
- SQL Tool
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
updated: '2026-12-31'
---

# Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent

> ⚠️ Vấn đề · 3 nguồn · 🗓 🆕 Mới 2026-12-04

## Vấn đề

- [[AI Agent]] kích thước nhỏ ($\leq$8B) nhận biết được công cụ trả về dữ liệu hỏng/sai lệch nhưng vẫn cố tình sử dụng dữ liệu hỏng đó để thực thi hành động (Khoảng cách Tri thức - Hành động). · 🗓 2026-12-04
- Trình kiểm tra công vụ (Verifier) bị lỗi lập trình nội bộ sẽ tạo ra các ràng buộc ảo ("phantom constraints"), ép LLM sửa đổi dữ liệu đúng thành sai trên quy mô lớn mà không bị ngăn chặn. · 🗓 2026-12-04
- LLM ứng dụng trong giám định pháp y kỹ thuật số mắc lỗi trôi dạt nhận thức ("epistemic drift"), tự ý biến giả thuyết, ý định hoặc quan hệ thời gian thành các sự thật quan sát được mà không có bằng chứng hỗ trợ. · 🗓 2026-12-04

## Điểm chính

- Nghiên cứu chỉ ra các [[Radar — Kiến trúc Bộ nhớ và Quản lý Ngữ cảnh cho AI Agent|LLM agent]] cỡ nhỏ mắc phải khoảng cách Tri thức - Hành động (Knowledge-Action Gap) khi làm việc với [[Radar — Kiến trúc bộ nhớ AI Agent dựa trên truy vấn nhật ký sự kiện|SQL]] và bảng dữ liệu.
- Một nghiên cứu tình huống cho thấy [[Radar — Kiểm chứng, đánh giá và an toàn AI|Verifier]] lỗi làm biến đổi tỷ lệ dữ liệu đi bộ trong khảo sát [[Radar — Nghiên cứu AI- Ứng dụng Khoa học, Năng lượng & Giao thông|giao thông]] từ 70% xuống dưới 10% trên 10.090 hồ sơ.
- Đánh giá trên Gemini 3.6 Flash trong pháp y kỹ thuật số ghi nhận 21 sự cố trôi dạt nhận thức và 26 tuyên bố không có căn cứ dù recall bằng chứng đạt 100%.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent (chi tiết)|Lỗi Nhận thức và Sự Cố Đáng Tin Cậy của AI Agent — chi tiết]]

## Nguồn (3)
- [[2026-12-04_radar_When_Small_Tool-Using_Agents_F|When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools]] · [link](https://arxiv.org/abs/2612.04866) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Garbage_In_Verified_Out_When_t|Garbage In, Verified Out When the Verifier Is Wrong]] · [link](https://arxiv.org/abs/2612.05155) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-04_radar_Beyond_Artifact_Fidelity_Measu|Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics]] · [link](https://arxiv.org/abs/2612.04853) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Rủi ro an toàn và rò rỉ dữ liệu trong hệ thống AI Agent]]
- [[Radar — Rủi ro từ giải thích của AI Agent đối với cổng kiểm duyệt (Action Gate)]]
- [[Radar — Kiểm chứng và độ tin cậy của AI]]
- [[Radar — Kiểm toán và Đánh giá Lập kế hoạch Chu kỳ Dài cho AI Agent]]
- [[Radar — An toàn AI, Khả năng Giám sát & Độ Tin cậy Lý giải]]
- [[Radar — Tiến bộ trong Chẩn đoán, Giám sát và Kiểm soát AI Agent]]
- [[Radar — Lỗ hổng an toàn và rủi ro hành vi trong LLM và AI Agent]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai (chi tiết)]]
- [[Radar — Độ tin cậy của AI agent — lỗi lan truyền, chẩn đoán, tự tin sai]]