---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-10
---

# Tối ưu hoá hiệu năng phần cứng AI Blackwell — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell]] · 1 nguồn · 🗓 2026-12-10

## Tổng hợp đầy đủ

Nghiên cứu [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|Flash-GDN2]] giải quyết rào cản hiệu năng và độ ổn định huấn luyện của [[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|Gated DeltaNet-2]] trên phần cứng NVIDIA Blackwell (SM100/[[Radar — Tối ưu hoá hiệu năng phần cứng AI Blackwell|B200]]). Bằng việc tách biệt cổng xóa (erase) và cổng ghi (write) theo từng kênh, kiến trúc đạt chất lượng chú ý tuyến tính cao nhưng dễ mất ổn định. Flash-GDN2 giới thiệu `kkt_frob` giúp chiếu hình elip điểm gần nhất và duy trì chứng nhận tính toán không bị bùng nổ gradient. Trên checkpoint GDN-2 1.45B công khai, phương pháp giảm độ biến thiên perplexity ($\Delta$PPL) từ 1,9–3,4 lần ở ngữ cảnh 64K/128K mà không cần huấn luyện lại. Về mặt thực thi, bộ kernel viết bằng CuTe DSL và Triton hoạt động không bị tràn bộ nhớ (0 spills), đạt tốc độ băng thông 6.484 GB/s khi giải mã.

---

## Nguồn (1)
- [[2026-12-10_radar_Flash-GDN2_Part_1_Fast_and_Spe|Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell]] · [link](https://arxiv.org/abs/2612.14177) · 📅 Thu, 10 Dec 2026 00:00:00 -0500