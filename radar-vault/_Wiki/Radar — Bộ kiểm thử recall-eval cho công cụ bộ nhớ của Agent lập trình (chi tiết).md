---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-12
---

# Bộ kiểm thử recall-eval cho công cụ bộ nhớ của Agent lập trình — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Bộ kiểm thử recall-eval cho công cụ bộ nhớ của Agent lập trình]] · 1 nguồn · 🗓 2026-12-12

## Tổng hợp đầy đủ

Các [[AI Agent]] lập trình cần công cụ bộ nhớ để duy trì sự nhất quán qua nhiều phiên làm việc, nhưng các bộ kiểm thử bộ nhớ hiện tại chỉ dựa trên đoạn chat hội thoại đơn thuần. Hugging Face phát hành tập dữ liệu `recall-eval` gồm 676 câu hỏi xây dựng từ hàng trăm ngàn tin nhắn thực tế của các agent như Claude Code, Codex, Cursor. Tập dữ liệu lưu trữ dưới dạng Parquet chuẩn hóa, bao gồm nhãn đúng ở cấp độ tin nhắn, giúp các nhà phát triển dễ dàng đánh giá độ chính xác của các công cụ lưu trữ bộ nhớ ([[Radar — Bộ kiểm thử recall-eval cho công cụ bộ nhớ của Agent lập trình|memory tools]]) do mình tự phát triển.

---

## Nguồn (1)
- [[2026-12-10_radar_Can_Your_Agents_Memory_Find_th|Can Your Agent's Memory Find the Answer? Introducing recall-eval]] · [link](https://huggingface.co/blog/recall-eval) · 📅 Wed, 09 Dec 2026 00:00:00 GMT