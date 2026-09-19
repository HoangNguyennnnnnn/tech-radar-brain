---
aliases:
- Wiki-memory Compile Evaluate Refine
- WiCER algorithm
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
summary: Thuật toán lặp lấy cảm hứng từ CEGAR nhằm thu hẹp khoảng cách biên dịch và
  khắc phục lỗi trong LLM Wiki.
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# WiCER (Wiki-memory Compile, Evaluate, Refine)

WiCER là thuật toán lặp lấy cảm hứng từ CEGAR nhằm thu hẹp khoảng cách biên dịch và khắc phục lỗi nghiêm trọng trong LLM Wiki theo pattern của Andrej Karpathy.

## Phương pháp và Vận hành thuật toán
WiCER (Wiki-memory Compile, Evaluate, Refine) là một thuật toán lặp lấy cảm hứng từ [[CEGAR (Counterexample-Guided Abstraction Refinement)]] nhằm thu hẹp [[Compilation Gap]]. Quá trình bắt đầu bằng việc biên dịch mù (blind compilation) các tài liệu nguồn thành một [[Knowledge base|wiki]], sau đó thực hiện vòng lặp đánh giá - chẩn đoán - tái biên dịch (evaluate-diagnose-recompile loop). Thuật toán sử dụng phản hồi từ các câu hỏi kiểm tra (QA feedback) để xác định các sự thật bị bỏ sót và buộc trình biên dịch phải giữ lại chúng trong các lần lặp tiếp theo [[Fact Pinning]].

Hệ thống mô hình hóa hệ thống bê tông $M$ dưới dạng một [[LLM-as-Judge Evaluation and Kripke Structure M|Kripke structure M]] với không gian trạng thái $S$, tập trạng thái ban đầu $S_0$, quan hệ chuyển tiếp $R \subseteq S \times S$, và hàm gán nhãn $L: S \to 2^{\mathrm{AP}}$. Đặt $F_t \subseteq Q_{\text{probe}}$ biểu diễn tập hợp các câu hỏi đạt điểm $\le 1$ tại lần lặp $t$. Trên tập con các câu hỏi có các sự thật quan trọng đã được ghim, tập lỗi co lại đơn giản theo tính đơn điệu: 
\[ F_t \cap \{q : \mathrm{facts}(q) \subseteq P_t\} \supseteq F_{t+1} \cap \{q : \mathrm{facts}(q) \subseteq P_t\} \]

Trong quá trình thực thi, mỗi lần lặp WiCER tiêu tốn khoảng 130K token đầu vào API và 17K token đầu ra. Với mức giá của Sonnet, chi phí cho mỗi vòng lặp dao động từ $1 đến $2 và hoàn thành trong khoảng 50 phút. Mỗi tác vụ trích xuất khoảng 50 đến 100 từ cho mỗi lỗi thất bại, so với khoảng 700 từ cho mỗi tài liệu nguồn gốc.

## Kết quả và Hiệu năng Thực nghiệm
Thông qua việc đánh giá trên 17 miền của [[RepLiQA (Benchmark)]] bao gồm 6.800 câu hỏi, WiCER chứng minh khả năng phục hồi vượt trội. 
- WiCER giảm tỷ lệ lỗi nghiêm trọng (catastrophic failure) xuống còn $24.8\%$ từ mức $55.1\%$, tương đương mức giảm tương đối **55%** so với phương pháp [[Full-context KV cache inference|full-context thô]].
- WiCER phục hồi **80%** chất lượng bị mất trong quá trình biên dịch mù, đạt điểm trung bình là 3.24 so với 3.47 của full-context thô.
- Trong tổng số 17 chủ đề, có 10 chủ đề đạt đỉnh ở lần lặp thứ 2, trong khi 7 chủ đề còn lại đạt đỉnh ở lần lặp thứ 1 hoặc không tăng thêm. Có 16/17 chủ đề cải thiện chất lượng rõ rệt, chỉ duy nhất 1 chủ đề không có sự tăng trưởng và hội tụ sớm.

Các nghiên cứu cắt bỏ (ablation study) trên toàn bộ 17 chủ đề xác nhận rằng chẩn đoán mục tiêu (targeted diagnosis) đóng góp mức tăng **+0.95**, trong khi ghim ngẫu nhiên (generic pinning) chỉ đóng góp **+0.16**. Điều này giúp chẩn đoán mục tiêu mang lại hiệu quả lớn hơn gấp 5.9 lần.

Xem thêm liên quan tại [[Kỹ thuật Nén KV Cache và Ngữ cảnh]], [[LLM Wiki Compiler]], và [[Đánh giá Thực nghiệm và Điều kiện Chính quy hóa LCC]].

## Liên quan
- [[Online WiCER framework]]
- [[LLM Wiki Pattern by Andrej Karpathy]]
- [[Online WiCER]]
- [[Wikipedia Domain Instantiation and Evaluation]]