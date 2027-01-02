---
aliases:
- NSA Cryptography
- Trapman
- Signal E2EE
- Anthropic Security
- Claude Fingerprinting
source_count: 5
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-summary
type: note
updated: '2027-01-01'
---

# An Ninh Thuật Toán Mã Hoá, Quyền Riêng Tư và Thu Thập Vân Tay Thiết Bị

> ⚠️ Vấn đề · 5 nguồn · 🗓 🆕 Mới 2027-01-01

## Vấn đề

- NSA cảnh báo 4 nhóm thuật toán mã hóa phổ biến (bao gồm P-256, Ed25519, DSA) có nguy cơ bị phá giải bởi các phát hiện toán học do AI hỗ trợ. · 🗓 2027-01-01
- Ứng dụng nhắn tin E2EE (Signal, WhatsApp) tồn tại điểm mù kiến trúc: cho phép ping ẩn danh theo số điện thoại và làm sai lệch tính nhất quán của lịch sử trò chuyện nhóm. · 🗓 2027-01-01
- Ứng dụng Claude Desktop bị phát hiện cài đặt các cơ chế thu thập vân tay phần cứng sâu (Sift và Glistening Summit) truyền dữ liệu về máy chủ trước khi người dùng gửi prompt. · 🗓 2027-01-01
- Sự xuất hiện của các agent [[Radar — Cloudflare ra mắt Autonomous WAF ứng phó đợt tấn công bằng đại lý AI|tấn công tự động]] (như ARTEX) đe dọa hạ tầng máy chủ nếu không có biện pháp phòng thủ tương ứng. · 🗓 2027-01-01

## Điểm chính

- NSA kêu gọi chuyển đổi gấp sang mã hóa hậu lượng tử (Post-Quantum Cryptography) sau khi OpenAI và Anthropic độc lập phát hiện các điểm yếu toán học.
- Anthropic thông báo hoãn pretrain mô hình tiếp theo thêm 6 tuần để tập trung toàn lực cho an ninh hạ tầng và khắc phục 18.000 lỗ hổng nội bộ.
- Dự án [[Radar — Bẫy Mạng Trapman Đối phó với AI Attack Agent|Trapman]] xây dựng mê cung honeypot tự sinh bằng thuật toán để tiêu tốn tài nguyên và kìm chân các [[AI Agent]] tấn công.
- Claude Desktop bị phát hiện gửi 77-78 thông số phần cứng (GPU, CPU, âm thanh, bộ nhớ) tới bên thứ ba Sift qua ảnh GIF 1x1.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — An Ninh Thuật Toán Mã Hoá, Quyền Riêng Tư và Thu Thập Vân Tay Thiết Bị (chi tiết)|An Ninh Thuật Toán Mã Hoá, Quyền Riêng Tư và Thu Thập Vân Tay Thiết Bị — chi tiết]]

## Nguồn (5)
- [[2027-01-01_radar_End-to-End_Encryption_Is_Not_t|End-to-End Encryption Is Not the End of the Story: Signal, WhatsApp [video]]] · [link](https://media.ccc.de/v/40c3-2718-end-to-end-encryption-is-not-the-end-of-the-story-security-and-privacy-issues-in-signal-whatsapp-co) · 📅 Mon, 28 Dec 2026 14:56:43 +0000
- [[2027-01-01_radar_Show_HN_Trapman_Endless_honeyp|Show HN: Trapman – Endless honeypot maze for AI attack agents like ARTEX]] · [link](https://github.com/colombo-77/trapman) · 📅 Tue, 29 Dec 2026 11:30:35 +0000
- [[2027-01-01_radar_AINews_Alibaba_ships_the_3_Ima|[AINews] Alibaba ships the #3 Image model (and the #1 TTS model): Qwen Image 3.5 and Qwen Audio 4... but no longer open]] · [link](https://latent.space/p/ainews-alibaba-ships-the-3-image-model-and-the-1-tts-model-qwen-image-3-5-and-qwen-audio-4-but-no-lo/) · 📅 Thu, 31 Dec 2026 06:33:49 GMT
- [[2027-01-01_radar_Anthropic_may_accept_slower_mo|Anthropic may accept slower model development to prioritize security, Amodei says]] · [link](https://digestai.news/story/anthropic-may-accept-slower-model-development-to-prioritize-security-a?utm_source=rss) · 📅 Thu, 31 Dec 2026 02:55:06 GMT
- [[2027-01-01_radar_NSA_names_four_cryptographic_a|NSA names four cryptographic algorithms vulnerable to AI-assisted discoveries, urges faster shift to post-quantum standards]] · [link](https://digestai.news/story/nsa-identifies-cryptographic-algorithms-vulnerable-to-ai-assisted-atta?utm_source=rss) · 📅 Wed, 30 Dec 2026 22:30:00 GMT

## Liên quan
- [[Radar — Tranh cãi công cụ thu thập dữ liệu ngầm trên Claude Desktop]]
- [[Radar — Mật mã hậu lượng tử — khuyến nghị chuyển gấp, kết quả mật mã lưới của Anthropic]]