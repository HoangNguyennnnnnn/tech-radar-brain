---
type: note
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/nghiên-cứu
- radar-detail
updated: '2026-12-12'
---

# Đánh giá Năng lực và Kiểm thử AI Agent trong Doanh nghiệp và Y tế — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Đánh giá Năng lực và Kiểm thử AI Agent trong Doanh nghiệp và Y tế]] · 9 nguồn · 🗓 2026-12-05

## Tổng hợp đầy đủ

Việc đưa [[AI Agent]] vào các quy trình doanh nghiệp đòi hỏi hệ thống kiểm thử toàn diện. Khung [[Radar — Đánh giá Năng lực và Kiểm thử AI Agent trong Doanh nghiệp và Y tế|HealthOpsBench]] xây dựng 40 nhiệm vụ hành chính từ dữ liệu thực tế ngành thần kinh ngoại trú tại Mỹ. Kết quả đánh giá 6 mô hình hàng đầu cho thấy Gemini 4 Neon đạt tỷ lệ hoàn thành cao nhất (46,7%), theo sau là Claude Opus 5.5 (42,1%), đồng thời việc chuyển từ giao diện màn hình sang API giúp nâng tỷ lệ hoàn thành tối đa lên 56%. Tìm hiểu về chi phí môi trường thực thi, nghiên cứu HarnessTax đánh giá 8 mô hình trên các khung Claude Code, Codex và Pi, phát hiện ra rằng môi trường chạy hầu như không thay đổi tỷ lệ thành công nhưng gây ra "thuế harness" tiêu tốn tới 2,1 lần chi phí token do phải gửi lại các định nghĩa công cụ và gợi ý hệ thống (system prompt).

Trong môi trường doanh nghiệp và công nghiệp, Syllo-Eval ra mắt giải pháp đánh giá agent từ dữ liệu vết (traces) tích lũy sẵn mà không cần cài đặt thêm thiết bị đo đạc, cung cấp các chỉ số kinh doanh và độ chi tiết cao. Trong mảng kỹ thuật cơ khí, CADAgentBench cung cấp môi trường sandbox đánh giá 11 agent trên 200 bài kiểm tra dựng hình 3D và tối ưu cấu trúc, mô hình cao điểm nhất đạt 75,0%. Đối với sinh học, Dream-Folding-Bench thử nghiệm 12 agent lập trình dự đoán cấu trúc protein 3D (CASP16): agent tốt nhất (Fable 5.2) đạt chỉ số GDT_TS 56,9 ở chế độ tra cứu cơ sở dữ liệu mở và 24,1 ở chế độ đóng. Nghiên cứu phân tích nhiệm vụ lâm sàng (bài 46) khẳng định rào cản phân quyền cho agent nằm ở bản chất các quyết định chưa rõ ràng trong nhiệm vụ hơn là năng lực của mô hình. Trong khi đó, khảo sát tổng quan 55 nghiên cứu (bài 55) định hình 4 phương pháp phân tích vết thực thi agent để định vị lỗi và tối ưu hóa hệ thống. Cuối cùng, khung Intervention-to-Skill (I2S) cho phép mô hình nhỏ học hỏi từ các lần can thiệp của mô hình lớn để tạo ra kỹ năng tái sử dụng, giúp giảm tới 63,2% lượng token sử dụng và nâng điểm chất lượng nhiệm vụ thêm 27,1 điểm trên ALFWorld, WebShop và ScienceWorld.

---

## Nguồn (9)
- [[2026-12-05_radar_HealthOpsBench_Administrative_|HealthOpsBench: Administrative Work in Outpatient Neurology]] · [link](https://arxiv.org/abs/2612.06078) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_HarnessTax_How_Much_Does_the_H|HarnessTax: How Much Does the Harness Matter for Coding Agents?]] · [link](https://arxiv.org/abs/2612.05657) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_From_Intervention_to_Skill_Evo|From Intervention to Skill: Evolving Small--large Language Model Collaboration]] · [link](https://arxiv.org/abs/2612.05100) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Evaluating_Enterprise_Agents_F|Evaluating Enterprise Agents From the Traces They Leave]] · [link](https://arxiv.org/abs/2612.05459) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Dream-Folding-Bench_Can_Coding|Dream-Folding-Bench: Can Coding Agents Fold Proteins on Their Own?]] · [link](https://arxiv.org/abs/2612.05675) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_CADAgentBench_Benchmarking_LLM|CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows]] · [link](https://arxiv.org/abs/2612.06015) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_Beyond_Competence_On_the_Deleg|Beyond Competence: On the Delegability of Expert Work to AI Agents A Study in Clinical Research]] · [link](https://arxiv.org/abs/2612.05529) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_An_Evaluation_Framework_for_Ag|An Evaluation Framework for Agentic AI in Manufacturing Standard Operation and Maintenance Procedures]] · [link](https://arxiv.org/abs/2612.05633) · 📅 Fri, 04 Dec 2026 00:00:00 -0500
- [[2026-12-05_radar_A_Survey_for_LLM_Agent_Traject|A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement]] · [link](https://arxiv.org/abs/2612.05702) · 📅 Fri, 04 Dec 2026 00:00:00 -0500

## Liên quan
- [[Radar — Hợp tác Scale AI và Google Cloud triển khai AI Agent doanh nghiệp]]