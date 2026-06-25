---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-06-25
status: draft
source_count: 5
---

# An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu]] · 5 nguồn · 🗓 2026-06-25

## Tổng hợp đầy đủ

- **Lỗ hổng nghiêm trọng của Cisco**: Lỗi CVE-2026-20230 trong Unified Communications Manager cho phép kẻ tấn công giành quyền root thông qua các yêu cầu HTTP không được xác thực đúng cách. Trong khi đó, lỗi zero-day CVE-2026-20245 trên thiết bị Cisco Catalyst SD-WAN đã bị khai thác từ trước để nâng cấp tài khoản admin lên quyền root tại một nhà cung cấp dịch vụ viễn thông.
- **Microsoft dùng AI chống tội phạm mạng**: Đơn vị Tội phạm Kỹ thuật số của Microsoft đã áp dụng phân tích AI kết hợp với Đạo luật RICO của Mỹ để triệt hạ hơn 200 tên miền và máy chủ điều khiển (C2) của hai dòng mã độc StealC và Amadey. Chiến dịch có sự tham gia của Europol và nhiều hãng bảo mật lớn, khôi phục khoảng 27 triệu thông tin đăng nhập bị đánh cắp.
- **Rò rỉ dữ liệu y tế từ AI (Bài 25)**: Các nhà nghiên cứu Đức phát hiện ra rằng các mô hình AI phân loại (discriminative AI) dùng trong chẩn đoán hình ảnh, điện tâm đồ (ECG) và bệnh án điện tử có thể bị tấn công MIA với tỷ lệ thành công "gần như hoàn hảo" đối với từng cá nhân, đặc biệt là những nhóm bệnh nhân ít xuất hiện trong dữ liệu huấn luyện.
- **Sự cố rò rỉ dữ liệu tại KDDI**: KDDI phát hiện truy cập trái phép vào hệ thống dịch vụ email do họ quản lý cho bản thân và các ISP địa phương khác vào ngày 17/6. Dù mật khẩu đã được băm và mã hóa, có tới 14,2 triệu địa chỉ email và mật khẩu (bao gồm cả các tài khoản đã ngừng hoạt động) có nguy cơ bị rò rỉ.
- **Tập dữ liệu PHANTOM (Bài 53)**: Nhằm hạ thấp rào cản nghiên cứu bảo mật cho VLM, PHANTOM cung cấp 47.524 mẫu tấn công đối nghịch được tạo sẵn bao phủ 10 danh mục nguy hại chính và 55 danh mục phụ, giúp các nhà nghiên cứu đánh giá độ an toàn và thiết lập các hàng rào phòng thủ hiệu quả hơn.

## Nguồn (5)
- [[2026-06-25_radar_The_hits_keep_on_coming_for_Ci|The hits keep on coming for Cisco vulnerabilities]] · [link](https://www.theregister.com/security/2026/06/24/the-hits-keep-on-coming-for-cisco-vulnerabilities/5261797) · 📅 Thu, 25 Jun 2026 00:27:53 +0200
- [[2026-06-25_radar_Microsoft_uses_AI_to_link_two_|Microsoft uses AI to link two malware operations in racketeering suit]] · [link](https://www.theregister.com/security/2026/06/24/microsoft-uses-ai-to-link-two-malware-operations-in-racketeering-suit/5261656) · 📅 Wed, 24 Jun 2026 19:42:22 +0200
- [[2026-06-25_radar_Medical_diagnosis_AIs_can_be_t|Medical diagnosis AIs can be tricked into telling whose data trained them]] · [link](https://www.theregister.com/ai-and-ml/2026/06/24/medical-diagnosis-ais-can-be-tricked-into-telling-whose-data-trained-them/5261501) · 📅 Wed, 24 Jun 2026 17:01:00 +0200
- [[2026-06-24_radar_You_have_got_to_be_KDDI-ng_Jap|You have got to be KDDI-ng – Japanese telco exposes 14.2 million managed email credentials]] · [link](https://www.theregister.com/cyber-crime/2026/06/24/you-have-got-to-be-kddi-ng-japanese-telco-exposes-142-million-managed-email-credentials/5260555) · 📅 Wed, 24 Jun 2026 06:56:48 +0200
- [[2026-06-24_radar_PHANTOM_A_Large-Scale_Dataset_|PHANTOM: A Large-Scale Dataset of Multimodal Adversarial Attacks for Vision-Language Models]] · [link](https://arxiv.org/abs/2606.24388) · 📅 Wed, 24 Jun 2026 00:00:00 -0400
