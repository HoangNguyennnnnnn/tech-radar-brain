---
type: note
aliases:
- Query Fan-Out
- LLM API
- Web Search LLM
- GPT-5.6
- Claude Sonnet 5.5
- Gemini 3.6 Flash
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-summary
updated: '2026-12-22'
---

# Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn

> 🔬 Nghiên cứu · 1 nguồn · 🗓 🆕 Mới 2026-12-04

## Điểm chính

- Đề xuất phương pháp kiểm toán độc lập quy trình "query fan-out" (LLM tự viết lại truy vấn để tìm kiếm web) thông qua API công khai.
- Chỉ 9% trong số 2,015 truy vấn phái sinh khớp hoàn toàn với câu lệnh gốc của người dùng; hệ thống OpenAI có tỷ lệ trùng khớp là 0%.
- Chỉ 13% truy vấn phái sinh xuất hiện lặp lại chính xác giữa các lần chạy trùng lặp; quyết định có tìm kiếm hay không bị đảo ngược trong 18/192 kịch bản.
- Mô hình thể hiện sự thiên vị nguồn tin: Google trích dẫn YouTube chiếm 11% nguồn; DeepSeek trích dẫn 11% tên miền [[Radar — Nvidia — điều tra của SEC, chip lậu sang Trung Quốc và biến động lãnh đạo|Trung Quốc]] (chủ yếu là truyền thông [[Radar — Phát hiện chiến dịch thông tin và truy vết tin sai|nhà nước]]).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn (chi tiết)|Kiểm toán độc lập cơ chế truy vấn web trên API của các LLM lớn — chi tiết]]

## Nguồn (1)
- [[2026-12-04_radar_An_Approach_to_the_External_Au|An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs]] · [link](https://arxiv.org/abs/2612.03698) · 📅 Thu, 03 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Đánh giá khả năng định vị lỗi sai của LLM trên nhật ký vết hoạt động (Traces)]]
- [[Radar — Chỉ số Tự nhận thức (Self-Awareness Index) ở các LLM hàng đầu]]
- [[Radar — Trí tuệ Bầy đàn và Đời sống Nhân tạo trong Không gian Mở]]