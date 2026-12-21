---
source_count: 1
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
type: note
updated: 2026-12-18
---

# Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM]] · 1 nguồn · 🗓 2026-12-18

## Tổng hợp đầy đủ

Các bài kiểm thử tiêu chuẩn thường coi câu nói "Tôi không biết" của LLM là bằng chứng cho thấy mô hình thiếu tri thức về sự thật đó. Nghiên cứu trên Llama-3.1-8B-Instruct và [[Radar — Ảnh hưởng của Độ Phổ biến Thực thể Đến Hành vi Từ chối Trả lời của LLM|Gemma-2]]-9B-it đã bác bỏ giả định này bằng cách chia tập dữ liệu PopQA theo độ phổ biến của thực thể trên Wikipedia. 
Kết quả cho thấy một định kiến nguy hiểm: Mô hình có xu hướng đoán mò hoặc bịa đặt đối với các thực thể nổi tiếng mà nó không biết (chỉ từ chối 18%), trong khi lại từ chối trả lời một cách hệ thống đối với các thực thể ít phổ biến ngay cả khi nội tại mô hình biết chính xác đáp án (tỷ lệ từ chối lên tới 61%). Phân tích nội tại cho thấy sự quen thuộc của thực thể đã chi phối hành vi của mô hình, đòi hỏi các hệ thống đánh giá trong tương lai phải so sánh các câu hỏi trong cùng một nhóm độ phổ biến thực thể để có kết quả khách quan.

---

## Nguồn (1)
- [[2026-12-18_radar_Does_a_Language_Model_Say_I_Do|Does a Language Model Say "I Don't Know" Because It Lacks the Fact, or Because the Entity Is Obscure?]] · [link](https://arxiv.org/abs/2612.26014) · 📅 Thu, 17 Dec 2026 00:00:00 -0500