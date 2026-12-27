---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-27
status: draft
source_count: 4
---

# Tự cải tiến Khứ hồi cho Agent AI (Agent RSI) — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tự cải tiến Khứ hồi cho Agent AI (Agent RSI)]] · 4 nguồn · 🗓 2026-12-27

## Tổng hợp đầy đủ

Các nghiên cứu mới tập trung giải quyết bài toán Tự cải tiến khứ hồi (Recursive Self-Improvement - RSI) cho [[Radar — Nghiên cứu AI- Hệ thống Agent, lập kế hoạch và chất lượng mã nguồn|hệ thống agent]] mà không làm tăng chi phí cập nhật trọng số mô hình gốc. 
- Khung **[[Radar — Tự cải tiến Khứ hồi cho Agent AI (Agent RSI)|NavRSI]]** giới thiệu phương pháp tìm kiếm dựa trên đường biên Pareto động, kết hợp bộ kỹ năng **NavSkill** để đúc kết kinh nghiệm thành công/thất bại từ các lần chạy trước. Kỹ thuật này giúp điều chỉnh linh hoạt các điểm can thiệp (hooks) của agent, giúp cân bằng giữa độ chính xác bài toán, mức tiêu thụ token và chi phí gọi công cụ.
- Hệ thống **RSIGraph** giải quyết rào cản lý luận đồ thị quy mô lớn bằng cách áp dụng chiến lược chia để trị. Trình lập kế hoạch tự cải tiến sẽ học cách phân hoạch đồ thị theo ngữ cảnh bài toán, tạo câu hỏi con cho các agent chuyên biệt và hợp nhất kết quả qua master agent.
- Trong mô hình AI-train-AI, khung **EDL** kết hợp cùng chính sách **Operation-aware Evidence Control (OEC)** giúp agent phân tích mã lỗi, tài nguyên tiêu tốn và hướng thuật toán đã thử. Từ đó, agent đưa ra quyết định thông minh hơn về việc khi nào nên kết hợp mã nguồn hoặc chuyển hướng thử nghiệm, tránh lãng phí ngân sách tính toán.
- Khung **Multivac-RSI** giải quyết bài toán tự tiến hóa bằng cách tách biệt thuật toán cải tiến và môi trường thử nghiệm. Agent có thể tự điều chỉnh các bước lập luận và tối ưu hóa thuật toán tiến hóa của chính nó trong một vòng lặp kín, đồng thời đảm bảo không gây ra sự cố nhờ cổng kiểm soát **Unified Gate** giúp cách ly phần cứng.

## Nguồn (4)
- [[2026-12-26_radar_Multivac-RSI_Enabling_General_|Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate]] · [link](https://arxiv.org/abs/2612.39353) · 📅 2026-12-25T00:00:00.000Z
- [[2026-12-18_radar_NavRSI_Navigating_Multi-Object|NavRSI: Navigating Multi-Objective Recursive Self-Improvement of Agent Harnesses]] · [link](https://arxiv.org/abs/2612.25663) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_RSIGraph_A_Recursively_Self-Im|RSIGraph: A Recursively Self-Improving Planner for Scalable Graph Reasoning]] · [link](https://arxiv.org/abs/2612.25152) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
- [[2026-12-18_radar_Evidence-Driven_Discovery_Loop|Evidence-Driven Discovery Loops for AI-Train-AI: From Trials to Better Decisions]] · [link](https://arxiv.org/abs/2612.26017) · 📅 Thu, 17 Dec 2026 00:00:00 -0500
