---
source_count: 10
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: '2026-12-12'
---

# Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic]] · 10 nguồn · 🗓 2026-12-06

## Tổng hợp đầy đủ

Mười tin từ 29/11 đến 05/12 kể một chuỗi liền mạch: một lab AI công bố kết quả [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|mật mã lưới]], NSA hối thúc chuyển sang [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|mật mã hậu lượng tử]], tin đồn [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|ECC P-256]] bị phá lan ra, rồi Anthropic và OpenAI ra tuyên bố chung.

### Kết quả mật mã lưới của Anthropic (17/11 – 01/12)

- Andrew Curran: Anthropic đạt đột phá lớn về phân tích mã lý thuyết, trình bày 17/11 tại Lattice Frontier Workshop kín ở MIT CSAIL, có chuyên gia chuẩn hậu lượng tử của NIST tham dự. [[2026-11-30_radar_Anthropic_has_made_a_major_bre|nguồn]]
- Đánh giá ban đầu của các nhà mật mã được Anthropic chia sẻ kết quả từ 16/11: hoan nghênh nghiên cứu mật mã của lab AI có công bố trách nhiệm, đánh giá tác động lên [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|mật mã lưới]] (họ [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot|PQC]] chủ đạo). [[2026-12-01_radar_Initial_Assessment_of_Anthropi|nguồn]]
- Bài '[[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|Post-quantum cryptography]] is still safe': ngày 30/11 Anthropic công bố 4 bài toán học về [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|mật mã lưới]] kèm chứng minh Lean; bài chính đưa chiến lược mới cho bài toán lưới nền của ML-DSA/ML-KEM nhưng thuần lý thuyết, không ảnh hưởng hệ đang triển khai. [[2026-12-01_radar_Post-quantum_cryptography_is_s|nguồn]]

### NSA hối thúc chuyển đổi (02/12 – 03/12)

- NSA khuyến nghị chuyển NGAY sang mật mã hậu lượng tử để bảo vệ Hệ thống An ninh Quốc gia (NSS) và hạ tầng tới hạn, vì các phát hiện gần đây tác động trực tiếp tới an toàn của mật mã cổ điển (tin 560 điểm trên HN). [[2026-12-02_radar_NSA_Advises_Immediate_Transiti|nguồn]]
- OpenSSH khuyến nghị mọi kết nối SSH dùng trao đổi khoá hậu lượng tử; mặc định từ bản 9.0 (4/2022, sntrup761x25519-sha512), bổ sung thuật toán mới từ 9.9. [[2026-12-03_radar_OpenSSH_Post-Quantum_Cryptogra|nguồn]]
- Jason Donenfeld (WireGuard) công bố hướng WireGuard hậu lượng tử và WireGuard v2, viện dẫn các tiến bộ toán học nhờ AI có thể ảnh hưởng an ninh mật mã. [[2026-12-03_radar_Post_Quantum_WireGuard_WireGua|nguồn]]
- Cloudflare Radar công bố số liệu mức áp dụng mã hoá hậu lượng tử (147 điểm HN). [[2026-11-30_radar_Post-Quantum_Encryption_Adopti|nguồn]]

### Tin đồn ECC P-256 bị phá (04/12, chưa kiểm chứng)

- Bruce Schneier dẫn một "nguồn đáng tin" rằng ECC P-256 đã bị phá, trong bài về khuyến cáo của NSA. [[2026-12-05_radar_I_just_heard_from_a_reliable_s|nguồn]]
- Một bài phân tích đặt giả thuyết điểm yếu nằm ở đường cong elip 256-bit (ECC P-256 và Curve25519, dùng trong Chrome, Firefox, WireGuard, Signal, WhatsApp), rằng NSA đã biết từ năm 2015 nhưng giữ bí mật, và LLM có khả năng phân tích mật mã đã tự tìm lại kiểu tấn công này. [[2026-12-05_radar_Did_AI_rediscover_a_cryptograp|nguồn]]
- Theo các bài này, NSA khuyến cáo loại bỏ thuật toán ngoài danh mục CNSA 1.0/2.0 và chuyển sang P-384, P-521 hoặc giải pháp hậu lượng tử đã phê duyệt.

### Tuyên bố chung của Anthropic và OpenAI (05/12)

- Trong mấy tháng qua, khi thử các mô hình chưa phát hành, nhà nghiên cứu của hai lab độc lập tìm ra điểm yếu trong một phần mật mã bảo vệ internet. Điểm yếu nằm ở toán học nền và "luôn tồn tại", không phải lỗi của mô hình. [[2026-12-06_radar_Joint_statement_from_Anthropic|nguồn]]
- Không ảnh hưởng chuẩn hậu lượng tử của NIST (dựa trên nguyên lý toán học khác) và không phải mối đe doạ tức thời cho công chúng. Các điểm yếu này cũng không liên quan tới các bài [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic|mật mã lưới]] gần đây của Anthropic.
- Hai lab đã báo chính phủ Mỹ và phối hợp quyết định công bố gì, khi nào; thông cáo của chính phủ ngày 02/12 nhắc tới chính các phát hiện này. Tuyên bố không nêu tên thuật toán nào, nên chưa xác nhận tin đồn về ECC P-256.
- Hai lab rút việc chuyển hệ thống nội bộ sang hậu lượng tử từ "vài năm nữa" xuống nửa đầu 2027, hệ thống quan trọng xong sớm hơn. Họ hạn chế truy cập phát hiện, siết bảo mật quanh các mô hình mạnh nhất, không công bố phương pháp hay mốc thời gian phát hiện, và thêm biện pháp ngăn mô hình giúp tạo tấn công mới vào mật mã phổ biến.

## Nguồn (10)
- [[2026-12-03_radar_Post_Quantum_WireGuard_WireGua|Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth]] · [link](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) · 📅 Wed, 02 Dec 2026 21:26:00 +0000
- [[2026-12-03_radar_OpenSSH_Post-Quantum_Cryptogra|OpenSSH Post-Quantum Cryptography]] · [link](https://www.openssh.org/pq.html) · 📅 Wed, 02 Dec 2026 19:42:32 +0000
- [[2026-12-02_radar_NSA_Advises_Immediate_Transiti|NSA Advises Immediate Transition to Post-Quantum Cryptography]] · [link](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · 📅 Wed, 02 Dec 2026 15:52:27 +0000
- [[2026-12-01_radar_Post-quantum_cryptography_is_s|Post-quantum cryptography is still safe]] · [link](https://blog.cloudflare.com/pq-is-still-safe/) · 📅 Tue, 01 Dec 2026 01:34:31 +0000
- [[2026-12-01_radar_Initial_Assessment_of_Anthropi|Initial Assessment of Anthropic's Findings on Lattice Cryptography]] · [link](https://cirg.org/statements/1/) · 📅 Mon, 30 Nov 2026 22:55:32 +0000
- [[2026-11-30_radar_Post-Quantum_Encryption_Adopti|Post-Quantum Encryption Adoption]] · [link](https://radar.cloudflare.com/post-quantum) · 📅 Sun, 29 Nov 2026 23:31:48 +0000
- [[2026-11-30_radar_Anthropic_has_made_a_major_bre|Anthropic has made a major breakthrough in theoretical cryptanalysis]] · [link](https://twitter.com/AndrewCurran_/status/2127127873802911864) · 📅 Sun, 29 Nov 2026 19:54:02 +0000
- [[2026-12-05_radar_I_just_heard_from_a_reliable_s|I just heard from a reliable source that ECC P-256 was broken]] · [link](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html) · 📅 Fri, 04 Dec 2026 21:25:29 +0000
- [[2026-12-05_radar_Did_AI_rediscover_a_cryptograp|Did AI rediscover a cryptographic attack NSA had known since 2015?]] · [link](https://an.dywa.ng/ecc.html) · 📅 Fri, 04 Dec 2026 16:00:11 +0000
- [[2026-12-06_radar_Joint_statement_from_Anthropic|Joint statement from Anthropic and OpenAI on recent advances in cryptography]] · [link](https://www.anthropic.com/news/joint-statement-cryptography) · 📅 Sat, 05 Dec 2026 17:22:31 +0000

## Liên quan
- [[Radar — Các nhà nghiên cứu mật mã phản đối chính sách hạn chế mô hình của OpenAI và]]
- [[Radar — NSA cân nhắc hạn chế công trình nghiên cứu mật mã học ứng dụng AI]]