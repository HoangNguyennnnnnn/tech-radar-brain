---
aliases:
- Sakana Fugu
- Fugu
source_count: 2
sources:
- 00_Inbox\2026-06-23_Sakana_Fugu_Guide_2026_Pricing_API_Bench.md
- '[[2026-06-23_Sakana_Fugu_Guide_2026_Pricing_API_Bench|2026-06-23 Sakana Fugu Guide
  2026 Pricing API Bench]]'
status: draft
tags:
- type/note
type: note
updated: '2026-07-24'
---

# Sakana Fugu

- **Type**: [[AI Agent]] / [[Frontier LLMs]] Platform
- **Summary**: Nền tảng hệ thống tác nhân thông minh phát triển bởi [[Sakana AI]] tại Tokyo, nổi bật với cơ chế điều phối đệ quy và nhóm tác nhân thay thế linh hoạt.
- **Aliases**: Fugu, Sakana Fugu Ultra, fugu-ultra-20260615

Sakana Fugu là nền tảng [[AI Agent|tác nhân AI]] tiên tiến được phát triển bởi [[Sakana AI]], một phòng nghiên cứu trí tuệ nhân tạo có trụ sở tại Tokyo. Các ứng dụng bản beta của hệ thống này đã chính thức mở cửa từ tháng 04/2026, cung cấp giao diện lập trình ứng dụng tương thích với chuẩn OpenAI. 

### Kiến trúc và Phương pháp Điều phối
Nền tảng được xây dựng dựa trên một hồ tác nhân có thể thay thế (swappable agent pool), cho phép hệ thống tự động định tuyến thông minh nhằm tránh các sự cố từ nhà cung cấp. Sakana Fugu sử dụng một mô hình điều phối viên [[Học tăng cường]] (learned coordinator LLM) được huấn luyện theo phương pháp đệ quy để tối ưu hóa quá trình định tuyến tác vụ. Nền tảng này dựa trên nền tảng nghiên cứu từ [[Trinity and Conductor]] được trình bày tại hội nghị ICLR 2026. Cụ thể, The Conductor là phương pháp học các chiến lược điều phối bằng ngôn ngữ tự nhiên thông qua [[Học tăng cường]], trong khi Trinity đóng vai trò là mô hình điều phối viên LLM tiến hóa.

Hệ thống hỗ trợ tính năng mở rộng tại thời điểm kiểm thử (test-time scaling) thông qua cơ chế đệ quy, cho phép mô hình tự đánh giá kết quả đầu trung gian và kích hoạt chu trình sửa lỗi khi cần thiết. Ngoài ra, nền tảng tích hợp tính năng từ chối tác nhân (agent opt-outs) để tuân thủ các ràng buộc về dữ liệu, quyền riêng tư và pháp lý. Về mặt vận hành, [[Sakana AI]] đặt mục tiêu huấn luyện và đánh giá lại các phiên bản cập nhật của mô hình Fugu trong vòng khoảng hai tuần kể từ khi một mô hình tiên tiến mới (frontier model) chính thức ra mắt công cộng. Trong môi trường lập trình Python, mẫu khởi động nhanh sử dụng định danh mô hình là `fugu-ultra-20260615`.

### Bảng Biến thể và Biểu phí Dịch vụ
Hệ thống cung cấp hai hình thức thanh toán chính gồm các gói đăng ký định kỳ hàng tháng và biểu phí trả theo mức sử dụng (pay-as-you-go) cho biến thể Sakana Fugu Ultra. Chiến lược kinh tế của [[Sakana AI]] chỉ ra rằng phương pháp điều phối hệ thống có thể tiết kiệm chi phí hơn so với việc gọi trực tiếp một mô hình đắt đỏ nhất cho mọi tác vụ. Theo cơ chế thanh toán đơn giá (single-rate billing), khi nhiều tác nhân chạy song song, người dùng chỉ thanh toán một mức giá dựa trên mô hình cao cấp nhất mà không bị cộng dồn các khoản phí.

| Gói / Biến thể Dịch vụ | Hình thức thanh toán | Chi tiết giá / Hạn mức |
| :--- | :--- | :--- |
| **Standard Plan** | Thu phí hàng tháng | $20 / tháng |
| **Pro Plan** | Thu phí hàng tháng | $100 / tháng |
| **Max Plan** | Thu phí hàng tháng | $200 / tháng |
| **Sakana Fugu Ultra** | Trả theo mức sử dụng (Pay-as-you-go) | \$5 / 1M input tokens, \$30 / 1M output tokens, \$0.50 / 1M cached input tokens (áp dụng mức phí cao hơn cho ngữ cảnh trên 272K tokens) |

### Hiệu năng Benchmark và Giới hạn Địa lý
Sakana Fugu Ultra đạt được các kết quả đánh giá ấn tượng trên nhiều bộ dữ liệu và chuẩn đo lường tiêu chuẩn:

| Tiêu chí / Benchmark | Điểm số của Sakana Fugu Ultra |
| :--- | :--- |
| **SWE Bench Pro** | 73.7 |
| **LiveCodeBench v6** | 93.2 |
| **GPQA Diamond** | 95.5 |
| **Humanity's Last Exam** | 50.0 |
| **AutoResearch (BPB)** | 0.9774 |

Trong thực tế ứng dụng lập trình, một kỹ sư ghi nhận rằng Sakana Fugu Ultra đã phát hiện tới hơn 20 vấn đề trong quá trình đánh giá mã nguồn (code review), trong khi các công cụ thông thường khác chỉ tìm thấy khoảng ba lỗi. 

Tuy nhiên, tài liệu câu hỏi thường gặp (FAQ) chính thức xác nhận rằng Sakana Fugu Ultra và Sakana Fugu hiện vẫn chưa hỗ trợ cho mục đích thương mại và sản xuất tại Liên minh Châu Âu (EU) và Khu vực Kinh tế Châu Âu (EEA) do các công tác hoàn thiện tuân thủ Quy định chung về bảo vệ dữ liệu (GDPR). Lưu ý rằng các thông tin hướng dẫn độc lập được ghi nhận qua trang `SakanaFugu.com` hoàn toàn không có sự liên kết chính thức với [[Sakana AI]].

## Liên quan
- [[AutoGPT Platform]]
- [[AutoGPT]]