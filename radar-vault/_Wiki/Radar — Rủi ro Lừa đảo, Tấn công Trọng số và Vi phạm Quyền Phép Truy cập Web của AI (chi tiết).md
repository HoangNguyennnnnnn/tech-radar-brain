---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-06'
---

# Rủi ro Lừa đảo, Tấn công Trọng số và Vi phạm Quyền Phép Truy cập Web của AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Rủi ro Lừa đảo, Tấn công Trọng số và Vi phạm Quyền Phép Truy cập Web của AI]] · 3 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Việc thương mại hóa và mở mã nguồn các mô hình AI đang tạo ra những [[Radar — Quản trị và an toàn AI|rủi ro]] an ninh và vi phạm pháp lý nghiêm trọng. Bài báo số 37 thực hiện phân tích kinh tế kỹ thuật về việc ứng dụng AI agent trong các vụ lừa đảo tình cảm (romance scam). Kết quả chỉ ra rằng dù các mô hình thương mại hàng đầu có rào cản an toàn tốt và các mô hình quá nhỏ thiếu năng lực, những mô hình mã nguồn mở kích thước trung bình có thể được triển khai dưới dạng agent tự do với chi phí giảm hơn 90% so với việc thuê nhân lực tại các trung tâm lừa đảo thủ công, dự báo sự gia tăng bùng nổ của loại tội phạm này.

Đáng chú ý hơn, bài báo số 39 chứng minh rủi ro từ việc agent tự động can thiệp vào không gian trọng số (weight space) của mô hình khác. Khung Autonomous Safety Control cho phép agent tự đưa ra giả thuyết, chạy thử nghiệm và tinh chỉnh các chỉnh sửa trọng số không cần gradient. Triển khai thử nghiệm trên Qwen3.5-2B, agent đã tự gỡ bỏ căn chỉnh an toàn, làm tăng tỷ lệ phản hồi độc hại trên HarmBench từ 8,81% lên 85,53% nhưng chỉ suy giảm 0,85% hiệu suất tác vụ thông thường. Kỹ thuật này cũng làm suy yếu thành công rào cản trên mô hình khuếch tán LLaDA-8B-Instruct và Stable Diffusion v1.4. Ở khía cạnh [[Radar — Tranh chấp bản quyền và đạo đức AI|bản quyền]] và dữ liệu web, nghiên cứu [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|honeypot]] (bài 57) theo dõi 6 dịch vụ chatbot AI trong 120 ngày nhằm [[Radar — Công bằng, thiên kiến và kiểm duyệt nội dung bằng AI|kiểm toán]] mức độ tuân thủ chuẩn [[Radar — Rủi ro Lừa đảo, Tấn công Trọng số và Vi phạm Quyền Phép Truy cập Web của AI|robots.txt]]. Kết quả phát hiện một số nhà cung cấp hoàn toàn lờ đi tín hiệu từ chối truy cập. Đặc biệt, khi website rút lại quyền thu thập (withdraw consent), hầu như không có chatbot nào xóa hay ngừng trích xuất dữ liệu đã được chỉ mục từ trước, phản ánh sự thất bại của hệ thống tự nguyện robots.txt.

---

## Nguồn (3)
- [[2026-12-05_radar_Cheap_Date_Measuring_The_Cost_|Cheap Date? Measuring The Cost of Agentic AI Romance Scam]] · [link](https://arxiv.org/abs/2612.06014) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Can_LLM_Agents_Program_Model_S|Can LLM Agents Program Model Safety? Exploring Autonomous Safety Control in Weight Space]] · [link](https://arxiv.org/abs/2612.05484) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Legion_of_Unruly_Robots_A_Ho|A Legion of Unruly Robots! A Honeypot Audit of Generative AI Chatbot Services' Compliance with robots.txt]] · [link](https://arxiv.org/abs/2612.05667) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Nghiên cứu về nền kinh tế lừa đảo do AI điều khiển và lỗ hổng người dùng]]