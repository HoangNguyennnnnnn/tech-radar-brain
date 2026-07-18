---
source_count: 3
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-07-07
---

# Các vụ bê bối tài chính, lừa đảo và lỗ hổng bảo mật ngân hàng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Các vụ bê bối tài chính, lừa đảo và lỗ hổng bảo mật ngân hàng]] · 3 nguồn · 🗓 2026-07-07

## Tổng hợp đầy đủ

- **Bê bối rò rỉ tài khoản Thủ tướng Úc**: Chi nhánh công ty tư vấn EY tại Úc đã sa thải hai nhân viên sau khi họ bị phát hiện truy cập trái phép vào chi tiết tài khoản ngân hàng của Thủ tướng Anthony Albanese. Hai nhân viên này là nhà thầu phụ do EY cử sang làm việc tại Ngân hàng Commonwealth Bank của Úc. Sự việc tiếp tục đẩy các công ty trong nhóm "Big Four" tư vấn vào tầm ngắm dư luận tại Úc sau hàng loạt bê bối trước đó của KPMG, Deloitte và PwC.
- **Rủi ro từ việc thiếu xác thực đa yếu tố (MFA)**: Một bài viết cảnh báo về tình trạng nhiều tổ chức tài chính vẫn không bắt buộc áp dụng xác thực đa yếu tố (MFA/2FA), tạo kẽ hở cho [[Radar — Tội phạm mạng và các mối đe dọa an ninh liên quan đến AI|tội phạm mạng]] chuyên nghiệp chiếm đoạt tài sản. Trong một vụ việc thực tế, kẻ trộm đã đánh cắp 30.000 USD từ tài khoản ngân hàng của một cụ bà 84 tuổi. Chúng xâm nhập vào tài khoản Gmail của nạn nhân, thiết lập các bộ lọc thư rác để tự động xóa mọi cảnh báo giao dịch từ ngân hàng, khiến nạn nhân hoàn toàn không hay biết về các khoản rút tiền hàng ngày.
- **Lỗ hổng kiến trúc của Điện toán bảo mật (Confidential Computing)**: Các nhà cung cấp công nghệ đang quảng bá điện toán bảo mật như một giải pháp kỹ thuật cốt lõi cho chủ quyền đám mây của châu Âu. Tuy nhiên, nghiên cứu từ nhà khoa học Muhammad Usama Sardar tại Đại học TU Dresden chỉ ra rằng giao thức xác thực từ xa (remote attestation) - cơ chế dùng để chứng minh máy chủ đang chạy trong một Môi trường thực thi đáng tin cậy (TEE) chưa bị sửa đổi - có một lỗi kiến trúc cơ bản. Sử dụng công cụ phân tích ProVerif, nghiên cứu chứng minh giao thức TLS được xác thực (attested TLS) không thực sự đảm bảo an toàn như các hãng chip Intel (với công nghệ TDX) hay Google Cloud cam kết.

---

## Nguồn (3)
- [[2026-07-07_radar_EY_sacks_staff_for_allegedly_a|EY sacks staff for allegedly accessing Australian Prime Minister’s bank account]] · [link](https://www.theregister.com/legal/2026/07/06/ey-sacks-staff-for-allegedly-accessing-australian-prime-ministers-bank-account/5266687) · 📅 Mon, 06 Jul 2026 03:29:57 +0200
- [[2026-07-06_radar_MFA-optional_banks_leave_safe_|MFA-optional banks leave safe doors (and accounts) wide open for thieves to pillage]] · [link](https://www.theregister.com/security/2026/07/05/mfa-optional-banks-leave-safe-doors-and-accounts-wide-open-for-thieves-to-pillage/5266161) · 📅 Sun, 05 Jul 2026 17:01:00 +0200
- [[2026-07-05_radar_Confidential_computings_core_t|Confidential computing's core trust mechanism is broken. The fix may not exist]] · [link](https://www.theregister.com/security/2026/07/04/confidential-computings-core-trust-mechanism-is-broken-the-fix-may-not-exist/5266056) · 📅 Sat, 04 Jul 2026 12:03:00 +0200