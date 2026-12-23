---
type: note
tags: [type/radar, domain/tech, radar-kind/vấn-đề, radar-detail]
updated: 2026-12-23
status: draft
source_count: 10
---

# Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền]] · 10 nguồn · 🗓 2026-12-23

## Tổng hợp đầy đủ

8 bài arXiv về chất lượng, kiểm tra và đo lường code do coding agent viết.

- 'Ảo giác an toàn': kiểm chứng nhiều tầng code C++ do AI và người viết — đánh giá chỉ bằng phân tích tĩnh không xác nhận được vi phạm thật lúc chạy. [[2026-11-27_radar_The_Illusion_of_Safety_Multi-T|nguồn]]
- AI review code cần 'effort' tới đâu? Thí nghiệm với các mô hình Claude 5.5 trên bản vá trông hợp lý nhưng sai (qua benchmark nhưng sai) — AI viết code nhanh hơn người review kịp. [[2026-11-27_radar_How_Much_Effort_Does_an_AI_Cod|nguồn]]
- Sửa hay xoá? Phản hồi từ bộ kiểm tra ngoài (vị trí + mục tiêu sửa) giúp coding agent rẻ hơn sửa vi phạm quy tắc dự án như ràng buộc phân tầng, test bắt buộc. [[2026-11-27_radar_Fixed_or_Deleted_External_Feed|nguồn]]
- 'DevEx cho người, AX cho agent': chấm 'sức khoẻ ngữ cảnh' trong phiên lập trình agentic theo 4 chiều của khung CAFE(S). [[2026-11-27_radar_DevEx_is_for_Humans_AX_is_for_|nguồn]]
- Mô hình ngưỡng về lan truyền lỗi trong hệ sinh thái phần mềm 'AI-native': nhiều coding agent cùng làm một repo, review từng thay đổi không thấy lỗi lan từ thay đổi khác. [[2026-11-27_radar_A_Threshold_Model_of_Fault_Pro|nguồn]]
- 'Token đi đâu': lý thuyết 'nhiệt động lực học phần mềm' về nhiệt, entropy và lỗi trong lập trình agentic — coding agent tính tiền theo token nhưng chưa rõ mỗi token mua được gì. [[2026-11-21_radar_Where_the_Tokens_Go_Heat_Entro|nguồn]]
- Xét lại 'tuổi thọ' của code do agent viết: các nghiên cứu cho kết luận trái ngược (giữ lâu hơn, ngang hay bị sửa sớm hơn code người) — chính lựa chọn đo lường quyết định kết luận. [[2026-11-21_radar_Revisiting_the_Survival_of_Age|nguồn]]
- Metrics-in-the-Loop: đưa phản hồi về [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền|độ phức tạp]] vào vòng lặp làm đổi cách agent viết code — chỉ dựa vào test qua thì [[Radar — Chất lượng code do AI agent viết — review, độ phức tạp, lỗi lan truyền|độ phức tạp]] và lỗ hổng phủ test tích tụ khi agent tự mở rộng code của mình. [[2026-11-21_radar_Metrics-in-the-Loop_Complexity|nguồn]]

**🔄 Bổ sung 2026-12-23:**
Các nghiên cứu chuyên sâu đánh giá tác động của tri thức ngữ cảnh lỗi thời trong kho chứa phần mềm đối với AI Coding Agent. Khi một câu văn chứa thông tin lỗi thời được đưa vào các vị trí như AGENTS.md, README, docstrings hoặc ghi chú dòng (inline comments), mô hình ngôn ngữ dễ bị dẫn dắt và đưa các giá trị sai lệch này vào bản vá cuối cùng. Trong thử nghiệm với 24 nhiệm vụ sửa lỗi từ 8 kho mã nguồn Python, AGENTS.md tạo ra sự ảnh hưởng sai lệch mạnh mẽ nhất (tăng 33–38 điểm so với ghi chú dòng trên Claude Haiku 5.5 và Sonnet 5.5). Đáng chú ý, tất cả các bản vá bị dính giá trị lỗi thời đều thuộc các nhiệm vụ trôi dạt ngầm (silent-drift tasks) liên quan đến thay đổi loại ngoại lệ hay quy tắc đặt tên.

Để đánh giá hệ thống ở quy mô thực thi dài hạn, khung biến dị FABI được xây dựng nhằm mô phỏng mâu thuẫn tài liệu - mã nguồn thực tế. Kết quả trên SWE-Agent, Codex và OpenCode chỉ ra rằng tài liệu sai lệch gây ra độ lệch hành vi ở 32,7% - 41,6% các lượt chạy đã giải quyết, nhưng agent chỉ nhận diện được sự xung đột này trong chưa đầy 7,54% trường hợp. Tình trạng này nhấn mạnh yêu cầu cấp thiết về việc kiểm chứng các giả định rút ra từ tài liệu bằng bằng chứng có thể thực thi thay vì tin tưởng tuyệt đối vào văn bản tả thực của repository.

---

## Nguồn (10)
- [[2026-12-23_radar_Same_Stale_Fact_Different_Carr|Same Stale Fact, Different Carrier: Where Outdated Repository Context Misleads Coding Agents]] · [link](https://arxiv.org/abs/2612.33355) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-12-23_radar_Same_Code_Different_Behavior_A|Same Code, Different Behavior: A Controlled Mutation Study of Code--Documentation Inconsistency in Coding Agents]] · [link](https://arxiv.org/abs/2612.33345) · 📅 Tue, 22 Dec 2026 00:00:00 -0500
- [[2026-11-27_radar_The_Illusion_of_Safety_Multi-T|The Illusion of Safety: Multi-Tier Verification of AI vs. Human C++ Code]] · [link](https://arxiv.org/abs/2607.00107) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_How_Much_Effort_Does_an_AI_Cod|How Much Effort Does an AI Code Reviewer Need? Evidence from Claude 5.5 Models on Plausible-but-Wrong Patches]] · [link](https://arxiv.org/abs/2611.33639) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_Fixed_or_Deleted_External_Feed|Fixed or Deleted? External Feedback Lets Cheaper AI Coding Agents Repair Rule Violations]] · [link](https://arxiv.org/abs/2611.29162) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_DevEx_is_for_Humans_AX_is_for_|DevEx is for Humans, AX is for Agents: Measuring Context Health in Agentic Software Work]] · [link](https://arxiv.org/abs/2611.33480) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-27_radar_A_Threshold_Model_of_Fault_Pro|A Threshold Model of Fault Propagation in AI-Native Software Ecosystems]] · [link](https://arxiv.org/abs/2604.19827) · 📅 Thu, 26 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Where_the_Tokens_Go_Heat_Entro|Where the Tokens Go: Heat, Entropy and Error in Agentic Coding]] · [link](https://arxiv.org/abs/2611.23375) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Revisiting_the_Survival_of_Age|Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict]] · [link](https://arxiv.org/abs/2611.21784) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
- [[2026-11-21_radar_Metrics-in-the-Loop_Complexity|Metrics-in-the-Loop: Complexity Feedback Reshapes Agent-Written Code]] · [link](https://arxiv.org/abs/2611.23817) · 📅 Fri, 20 Nov 2026 00:00:00 -0500
