---
source_count: 3
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-07-21
---

# Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI]] · 3 nguồn · 🗓 2026-07-21

## Tổng hợp đầy đủ

- **Bối cảnh và Lỗ hổng:** [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI|WordPress]] đã phát hành các bản vá khẩn cấp vào cuối ngày thứ Sáu cho hai lỗ hổng: [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI|CVE-2026-60137]] (lỗi SQL Injection mức độ trung bình) và [[Radar — Lỗ hổng WordPress nghiêm trọng bị khai thác hàng loạt bằng AI|CVE-2026-63030]] (lỗi REST API batch-route confusion mức độ nghiêm trọng). Khi kết hợp lại, chúng cho phép thực thi mã từ xa (RCE) mà không cần xác thực trước. Do tính chất nghiêm trọng, WordPress đã kích hoạt tính năng tự động cập nhật bắt buộc ở những nơi khả dụng.
- **Tác động thực tế:** Đến sáng thứ Bảy, các cuộc tấn công khai thác đã diễn ra mạnh mẽ. Ban đầu, tin tặc sử dụng mã khai thác công khai để đánh cắp thông tin xác thực đã băm (hashed credentials), sau đó tiến hành RCE khi có thêm chi tiết được công bố. Daniel Card, một chuyên gia tư vấn an ninh mạng, ước tính dựa trên mẫu khảo sát 3.500 trang web rằng khoảng dưới 15% số trang web WordPress hiện tại vẫn chưa được vá, tương đương khoảng 90 triệu trang web trên toàn cầu gặp nguy hiểm.
- **Vai trò của AI trong việc khai thác:** Các nhà nghiên cứu từ WatchTowr cho biết việc tái dựng lỗ hổng bằng các mô hình AI tiên tiến (frontier models) chỉ là vấn đề thời gian và chi phí token. Cụ thể, nhà nghiên cứu Adam Kues tại Searchlight Cyber đã sử dụng mô hình GPT-5.6 Sol Ultra của OpenAI với ngân sách 25 USD để tìm ra lỗ hổng RCE. Bằng cách điều chỉnh prompt gốc mà OpenAI dùng để giải giả thuyết toán học "Cycle Double Cover", Kues đã thiết lập hệ thống gồm 4 [[AI Agent]] chạy trong 6 giờ để quét và tìm ra cách khai thác WordPress thành công. Công cụ kiểm tra tính dễ bị tổn thương của hệ thống cũng được nhóm phát triển và lưu trữ tại địa chỉ `wp2shell.com`.

---

## Nguồn (3)
- [[2026-07-21_radar_Attackers_pummel_critical_Word|Attackers pummel critical WordPress vuln to create all sorts of mischief]] · [link](https://www.theregister.com/security/2026/07/20/attackers-pummel-critical-wordpress-vuln-to-create-all-sorts-of-mischief/5275265) · 📅 Mon, 20 Jul 2026 23:57:51 +0200
- [[2026-07-21_radar_Hackers_are_exploiting_recentl|Hackers are exploiting recently patched WordPress bugs, putting millions of websites at risk]] · [link](https://techcrunch.com/2026/07/20/hackers-are-exploiting-recently-patched-wordpress-bugs-putting-millions-of-websites-at-risk/) · 📅 Mon, 20 Jul 2026 15:35:37 +0000
- [[2026-07-21_radar_Exploit_brokers_pay_500k_for_W|Exploit brokers pay $500k for WordPress RCEs. I found one with GPT5.6 and $25]] · [link](https://slcyber.io/research-center/exploit-brokers-pay-500000-for-a-wordpress-rce-i-found-one-with-gpt5-6/) · 📅 Mon, 20 Jul 2026 08:13:36 +0000