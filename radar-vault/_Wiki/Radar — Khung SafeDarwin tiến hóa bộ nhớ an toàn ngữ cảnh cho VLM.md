---
type: note
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-summary
aliases:
- SafeDarwin
- Contextual Safety
- Vision-Language Models
- Safety Memory
- Anchored Evolution
- MM-SafetyBench++
updated: '2026-12-22'
status: draft
source_count: 1
---

# Khung SafeDarwin tiến hóa bộ nhớ an toàn ngữ cảnh cho VLM

> 📄 Thông tin · 1 nguồn · 🗓 🆕 Mới 2026-12-22

## Điểm chính

- SafeDarwin là khung không cần huấn luyện (training-free) giúp tiến hóa quần thể các chiến lược an toàn theo ngữ cảnh cho mô hình thị giác-ngôn ngữ.
- Khắc phục lỗi lạm dụng bộ nhớ sai thích ứng (maladaptive memory reuse) - hiện tượng học bài học an toàn làm hỏng các câu trả lời đúng vốn không cần bộ nhớ.
- Đưa vào bộ giám định nội dung cặp (pairwise content judge) đóng vai trò hàm độ thích nghi (fitness function) không cần nhãn.
- Thiết kế cơ chế tiến hóa neo (anchored evolution): biến thể chiến lược mới chỉ được thu nhận nếu đạt trận thắng ròng ở các đầu vào tiếp theo, trong khi chiến lược tổ tiên vẫn được giữ lại làm dòng ưu tú.
- Giảm tỷ lệ bộ nhớ làm hỏng câu trả lời đúng từ 8.1% xuống 3.4% và đạt độ chính xác ngữ cảnh 94.5% trên Qwen2.5-VL-7B (MM-SafetyBench++).

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Khung SafeDarwin tiến hóa bộ nhớ an toàn ngữ cảnh cho VLM (chi tiết)|Khung SafeDarwin tiến hóa bộ nhớ an toàn ngữ cảnh cho VLM — chi tiết]]

## Nguồn (1)
- [[2026-12-22_radar_SafeDarwin_Anchored_Evolution_|SafeDarwin: Anchored Evolution of Context-Conditioned Safety Memory for Vision-Language Models]] · [link](https://arxiv.org/abs/2612.29966) · 📅 Mon, 21 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Kỹ thuật huấn luyện học máy với nhãn nhiễu]]