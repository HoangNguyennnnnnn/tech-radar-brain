---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-summary]
aliases: ["Inverse Kinematics", "LLM Controller", "Bimanual Manipulation", "SciPy", "Damped Least Squares"]
updated: 2026-12-27
status: draft
source_count: 1
---

# Rủi ro phụ thuộc ẩn vào bộ giải IK trong mã điều khiển robot do LLM tạo

> ⚠️ Vấn đề · 1 nguồn · 🗓 🆕 Mới 2026-12-27

## Vấn đề

- Các chương trình điều khiển robot hai tay do LLM tạo ra có sự phụ thuộc ẩn vào thuật toán giải động học ngược (IK); chỉ cần cập nhật hoặc thay đổi cấu hình bộ giải IK, chương trình có thể thất bại đột ngột dù mã nguồn điều khiển và giao diện chuyển động giữ nguyên. · 🗓 2026-12-27
- Sự thay đổi bộ giải IK có thể khiến chương trình bỏ qua các bước xử lý dự phòng (fallback) đã thành công trước đó, làm giảm tỷ lệ thành công của nhiệm vụ từ 82.8% xuống còn 47.5%. · 🗓 2026-12-27

## Điểm chính

- Đóng băng mã chương trình robot hai tay do LLM sinh ra và thử nghiệm trên hai cấu hình IK khác nhau đối với cùng một bố cục nhiệm vụ.
- Thay đổi mục tiêu phụ của bộ giải Damped Least-Squares làm tỷ lệ thành công trung bình của nhiệm vụ kéo ngăn kéo giảm từ 82.8% xuống 47.5%.
- Với bộ giải trust-region reflective của SciPy, thay đổi tỷ lệ biến làm 27 trong số 135 trường hợp từng thành công chuyển sang thất bại.
- Khôi phục câu trả lời của bộ giải gốc ở truy vấn IK đầu tiên giải cứu được 55/126 trường hợp thất bại.

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Rủi ro phụ thuộc ẩn vào bộ giải IK trong mã điều khiển robot do LLM tạo (chi tiết)|Rủi ro phụ thuộc ẩn vào bộ giải IK trong mã điều khiển robot do LLM tạo — chi tiết]]

## Nguồn (1)
- [[2026-12-23_radar_Hidden_Solver_Dependencies_in_|Hidden Solver Dependencies in LLM-Generated Manipulation Controllers]] · [link](https://arxiv.org/abs/2612.32182) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
