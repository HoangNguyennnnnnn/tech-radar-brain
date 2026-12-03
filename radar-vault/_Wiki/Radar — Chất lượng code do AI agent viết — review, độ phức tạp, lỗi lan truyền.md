---
type: note
tags: [type/radar, domain/tech, radar-kind/nghiên-cứu, radar-summary]
aliases: ["AI code review", "coding agent", "độ phức tạp", "an toàn C++", "nhiều agent một repo"]
updated: 2026-12-03
status: draft
source_count: 8
---

# Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền

> 🔬 Nghiên cứu · 8 nguồn · 🗓 🆕 Mới 2026-12-03

## Điểm chính

- AI viết nhanh hơn người review kịp: thí nghiệm với các mô hình Claude 5.5 đo cần bao nhiêu 'effort' để bắt bản vá trông hợp lý nhưng sai [[2026-11-27_radar_How_Much_Effort_Does_an_AI_Cod|nguồn]].
- Test qua chưa đủ: độ phức tạp và lỗ hổng phủ test tích tụ khi agent tự mở rộng code — đưa chỉ số vào vòng lặp [[2026-11-21_radar_Metrics-in-the-Loop_Complexity|nguồn]]; bộ kiểm tra ngoài giúp agent rẻ sửa vi phạm quy tắc dự án [[2026-11-27_radar_Fixed_or_Deleted_External_Feed|nguồn]]; phân tích tĩnh không xác nhận được vi phạm thật trong code C++ [[2026-11-27_radar_The_Illusion_of_Safety_Multi-T|nguồn]].
- Nhiều agent cùng một repo: lỗi từ thay đổi này lan sang thay đổi khác mà review từng thay đổi không thấy [[2026-11-27_radar_A_Threshold_Model_of_Fault_Pro|nguồn]].
- Đo lường: tuổi thọ của code do agent viết cho kết luận trái ngược tuỳ cách đo [[2026-11-21_radar_Revisiting_the_Survival_of_Age|nguồn]]; 'nhiệt động lực học phần mềm' — mỗi token mua được gì [[2026-11-21_radar_Where_the_Tokens_Go_Heat_Entro|nguồn]]; sức khoẻ ngữ cảnh trong phiên lập trình (AX) [[2026-11-27_radar_DevEx_is_for_Humans_AX_is_for_|nguồn]].

## Chi tiết

📖 Đọc bản đầy đủ: [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền (chi tiết)|Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền — chi tiết]]

## Nguồn (8)
- [[2026-11-27_radar_The_Illusion_of_Safety_Multi-T|The Illusion of Safety: Multi-Tier Verification of AI vs. Human C++ Code]] · [link](https://arxiv.org/abs/2607.00107) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Much_Effort_Does_an_AI_Cod|How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches]] · [link](https://arxiv.org/abs/2611.33639) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fixed_or_Deleted_External_Feed|Fixed or Deleted? External Feedback Lets Cheaper AI Coding Agents Repair Rule Violations]] · [link](https://arxiv.org/abs/2611.29162) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DevEx_is_for_Humans_AX_is_for_|DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work]] · [link](https://arxiv.org/abs/2611.33480) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Threshold_Model_of_Fault_Pro|A Threshold Model of Fault Propagation in AI-Native Software Ecosystems]] · [link](https://arxiv.org/abs/2604.19827) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Where_the_Tokens_Go_Heat_Entro|Where the Tokens Go: Heat, Entropy and Error in Agentic Coding]] · [link](https://arxiv.org/abs/2611.23375) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Revisiting_the_Survival_of_Age|Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict]] · [link](https://arxiv.org/abs/2611.21784) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Metrics-in-the-Loop_Complexity|Metrics-in-the-Loop: Complexity Feedback Reshapes Agent-Written Code]] · [link](https://arxiv.org/abs/2611.23817) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
