---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
aliases:
- mật mã hậu lượng tử
- NSA
- OpenSSH
- WireGuard
- mật mã lưới
- Elliptic Curve Cryptography
- ECC P-256
- Curve25519
- Post-Quantum Cryptography
- AI Cryptanalysis
updated: '2027-01-01'
status: draft
source_count: 10
---

# Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic

> ⚠️ Vấn đề · 10 nguồn · 🗓 🔄 Cập nhật 2026-12-06

## Vấn đề

- NSA khuyến nghị chuyển ngay sang mật mã hậu lượng tử để bảo vệ hệ thống quốc gia, vì các phát hiện gần đây ảnh hưởng tới an toàn của mật mã cổ điển [[2026-12-02_radar_NSA_Advises_Immediate_Transiti|nguồn]]. · 🗓 2026-12-03
- Anthropic và OpenAI xác nhận đó chính là phát hiện của họ: khi thử các mô hình chưa phát hành, hai bên độc lập tìm ra điểm yếu ở toán học nền của một phần mật mã bảo vệ internet. Điểm yếu "luôn tồn tại", không ảnh hưởng chuẩn hậu lượng tử của NIST và không phải mối đe doạ tức thời; tuyên bố không nêu tên thuật toán nào và không công bố phương pháp [[2026-12-06_radar_Joint_statement_from_Anthropic|nguồn]]. · 🗓 2026-12-06
- Tin đồn CHƯA kiểm chứng: Bruce Schneier dẫn một "nguồn đáng tin" rằng ECC P-256 đã bị phá [[2026-12-05_radar_I_just_heard_from_a_reliable_s|nguồn]]; một bài khác đặt giả thuyết NSA biết kiểu tấn công này từ 2015 và AI đã tự tìm lại [[2026-12-05_radar_Did_AI_rediscover_a_cryptograp|nguồn]]. Tuyên bố chung của hai lab không xác nhận tên thuật toán. · 🗓 2026-12-05

## Điểm chính

- Mốc chuyển đổi: Anthropic và OpenAI rút việc chuyển hệ thống nội bộ sang hậu lượng tử từ "vài năm nữa" xuống nửa đầu 2027, hệ thống quan trọng xong sớm hơn [[2026-12-06_radar_Joint_statement_from_Anthropic|nguồn]]; OpenSSH khuyến nghị mọi kết nối dùng trao đổi khoá hậu lượng tử (mặc định từ 9.0) [[2026-12-03_radar_OpenSSH_Post-Quantum_Cryptogra|nguồn]]; WireGuard công bố hướng hậu lượng tử và v2 [[2026-12-03_radar_Post_Quantum_WireGuard_WireGua|nguồn]]; Cloudflare Radar công bố số liệu mức áp dụng [[2026-11-30_radar_Post-Quantum_Encryption_Adopti|nguồn]].
- Khuyến cáo kỹ thuật (theo các bài ngày 04/12): bỏ thuật toán ngoài danh mục CNSA 1.0/2.0, chuyển sang P-384, P-521 hoặc giải pháp hậu lượng tử đã phê duyệt [[2026-12-05_radar_I_just_heard_from_a_reliable_s|nguồn]].
- Mật mã lưới của Anthropic: trình bày 17/11 tại Lattice Frontier Workshop ở MIT CSAIL [[2026-11-30_radar_Anthropic_has_made_a_major_bre|nguồn]], công bố 4 bài toán học kèm chứng minh Lean ngày 30/11, được đánh giá là thuần lý thuyết, ML-KEM/ML-DSA vẫn an toàn [[2026-12-01_radar_Post-quantum_cryptography_is_s|nguồn]]. Tuyên bố chung nói các điểm yếu mới KHÔNG liên quan tới các bài mật mã lưới này [[2026-12-06_radar_Joint_statement_from_Anthropic|nguồn]].
- Cách các lab xử lý: báo chính phủ Mỹ và phối hợp quyết định công bố gì, khi nào; hạn chế truy cập phát hiện, siết bảo mật quanh các mô hình mạnh nhất, thêm biện pháp ngăn mô hình giúp tạo tấn công mới [[2026-12-06_radar_Joint_statement_from_Anthropic|nguồn]]. Giới mật mã hoan nghênh việc công bố có trách nhiệm [[2026-12-01_radar_Initial_Assessment_of_Anthropi|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic (chi tiết)|Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic — chi tiết]]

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
- [[Radar — An Ninh Thuật Toán Mã Hoá, Quyền Riêng Tư và Thu Thập Vân Tay Thiết Bị]]
- [[Radar — Bản tin Tổng hợp An ninh Mạng, Doanh thu và Nghiên cứu AI]]
- [[Radar — Các nhà nghiên cứu mật mã phản đối chính sách hạn chế mô hình của OpenAI và]]
- [[Radar — NSA cân nhắc hạn chế công trình nghiên cứu mật mã học ứng dụng AI]]
- [[Radar — Bảo mật Hạ tầng Web và Chống Hacking Agent bằng Honeypot]]
- [[Radar — Tranh luận kiểm soát AI — mô hình mở, minh bạch của lab, quyền của con người]]