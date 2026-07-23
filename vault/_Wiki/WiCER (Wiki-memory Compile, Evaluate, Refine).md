---
source_count: 2
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
---

# WiCER (Wiki-memory Compile, Evaluate, Refine)

[[WiCER (Wiki-memory Compile, Evaluate, Refine)]] là một thuật toán lặp lại được thiết kế để giải quyết "[[Compilation Gap]]" trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy]]. Mục tiêu của nó là biên dịch và cung cấp tri thức miền (domain knowledge) vào một tạo phẩm bền vững (persistent artifact) để phục vụ [[Large Language Model]] thông qua suy luận [[KV Cache]], đảm bảo truy cập ngữ cảnh với độ trễ dưới giây và không có lỗi truy xuất.

**Vấn đề giải quyết:**
Nghiên cứu chỉ ra rằng mặc dù [[Full-context KV cache inference]] vượt trội hơn [[Retrieval Augmented Generation]] trên tri thức được tuyển chọn, nhưng nó suy giảm chất lượng ở quy mô lớn do [[Attention Dilution]]. Hơn nữa, biên dịch mù quáng (blind compilation) các tài liệu thô thất bại hoàn toàn do [[Information Loss (Compilation)]] thảm khốc. [[WiCER]] ra đời để khắc phục những hạn chế này.

**Cơ chế hoạt động:**
Lấy cảm hứng từ [[CEGAR (Counterexample-Guided Abstraction Refinement)]], [[WiCER]] hoạt động theo một vòng lặp compile-evaluate-refine (biên dịch-đánh giá-tinh chỉnh) lặp đi lặp lại:
1.  **Compile (Biên dịch):** Biên dịch các tài liệu thô thành một wiki.
2.  **Evaluate (Đánh giá):** Đánh giá wiki đã biên dịch dựa trên các thăm dò chẩn đoán (diagnostic probes), thường là các câu hỏi.
3.  **Refine (Tinh chỉnh):** Xác định các sự kiện bị bỏ qua (dropped facts) trong quá trình biên dịch và sử dụng cơ chế "[[Fact Pinning]]" để buộc chúng phải được bảo toàn trong các lần biên dịch tiếp theo.

**Hiệu suất:**
*   Một đến hai lần lặp của [[WiCER]] có thể phục hồi 80% chất lượng bị mất do biên dịch mù quáng.
*   Giảm 55% tỷ lệ lỗi thảm khốc (catastrophic failures).
*   Nghiên cứu cắt bỏ (ablation study) xác nhận rằng lợi ích của [[WiCER]] đến từ chẩn đoán có mục tiêu (+0.95 điểm chất lượng), chứ không phải ghim chung chung (+0.16 điểm).
*   Trong các hệ thống triển khai, luồng truy vấn thực tế có thể đóng vai trò là tập thăm dò liên tục, giúp tinh chỉnh wiki dựa trên các câu hỏi người dùng thường gặp.

**Đóng góp chính:**
1.  Thuật toán [[WiCER]] với vòng lặp compile-evaluate-refine và [[Fact Pinning]] dựa trên lỗi.
2.  Nghiên cứu cắt bỏ xác nhận tầm quan trọng của chẩn đoán có mục tiêu.
3.  Đặc tả "operational envelope" cho các wiki [[KV Cache]], mô tả các lực đối lập như [[Attention Dilution]] và [[Information Loss (Compilation)]].
4.  Cung cấp công thức triển khai end-to-end.
5.  Bộ benchmark có thể tái tạo trên 17 miền và 6.800 câu hỏi sử dụng [[RepLiQA]].

**Ứng dụng:**
[[WiCER]] rất quan trọng cho các ứng dụng [[AI Agent]] hướng người dùng như chatbot hỗ trợ khách hàng, trợ lý chuyên biệt (ví dụ: pháp lý, bảo hiểm) và [[Knowledge base]] tương tác, nơi yêu cầu câu trả lời phải được căn cứ vào tri thức có thẩm quyền và có độ trễ thấp.

**Liên quan:** [[LLM Wiki Pattern by Andrej Karpathy]], [[Compilation Gap]], [[Full-context KV cache inference]], [[Retrieval Augmented Generation]], [[KV Cache]], [[CEGAR (Counterexample-Guided Abstraction Refinement)]], [[Cache-Augmented Generation (CAG)]], [[Attention Dilution]], [[Information Loss (Compilation)]], [[Fact Pinning]], [[RepLiQA]], [[LLM-as-Judge Evaluation]], [[Structured Knowledge Compilation]].

## Liên quan
- [[Nightly Dreaming (LLM Wiki)]]
- [[LLM Wiki App (lucasastorian)]]
- [[Wiki Compiler App (zhangpelf)]]
- [[State-aware Marginal Regret Scorer]]
- [[Regret Analysis (Online WiCER)]]
- [[KV Cache Sharing and Disaggregation]]
- [[KV Cache Optimization]]
- [[Learning Layers (LLM Wiki)]]
- [[Wiki Compiler Implementations (Insight)]]
- [[Wiki Compiler]]

## Cập nhật [2026-07-23]

[[WiCER (Wiki-memory Compile, Evaluate, Refine)]] là một thuật toán được giới thiệu bởi Huerta (2026) để biên dịch tri thức vào một wiki có cấu trúc, sau đó điền trước [[KV Cache]] của [[Large Language Model|LLM]] để suy luận nhanh và có căn cứ mà không có độ trễ truy xuất. Nó được lấy cảm hứng từ vòng lặp tinh chỉnh trừu tượng có hướng dẫn bằng ví dụ phản bác ([[CEGAR (Counterexample-Guided Abstraction Refinement)]]).

**Vòng lặp WiCER truyền thống:**
1.  **Compile (Biên dịch):** Biên dịch một corpus thành một wiki có cấu trúc.
2.  **Evaluate (Đánh giá):** Đánh giá wiki đã biên dịch dựa trên các câu hỏi thăm dò (probe questions).
3.  **Refine (Tinh chỉnh):**
    *   Chẩn đoán các sự kiện/thông tin bị thiếu (missing facts) dựa trên các lỗi QA (counterexample).
    *   Ghim (pin) các sự kiện bị thiếu đó.
    *   Biên dịch lại wiki.

**Giả định chính:**
Khung [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] truyền thống ngụ ý giả định một corpus cơ bản là **tĩnh**. Điều này có nghĩa là thông tin trong corpus không thay đổi đáng kể theo thời gian.

**Mối quan hệ với [[Streaming Knowledge Compilation]] và [[Online WiCER]]:**
*   **Hạn chế của giả định tĩnh:** Nghiên cứu về [[Streaming Knowledge Compilation]] chỉ ra rằng giả định corpus tĩnh của [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] thất bại trong nhiều miền giá trị cao, nơi thông tin liên tục phát triển (ví dụ: tài chính, y tế, Wikipedia).
*   **Mở rộng sang [[Online WiCER]]:** [[Online WiCER]] là một sự mở rộng của [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] được thiết kế để hoạt động trên một luồng tài liệu liên tục. Nó chuyển đổi vòng lặp tinh chỉnh của [[WiCER]] từ chẩn đoán phản ứng sang bảo trì tri thức chủ động, dựa trên dự đoán, bằng cách sử dụng [[Materiality Signal (ϕt)]].
*   **Biên dịch lại định kỳ:** Trong [[Online WiCER]], việc biên dịch lại [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] hoàn chỉnh vẫn được thực hiện định kỳ (mỗi Tr bước) để đảm bảo tính toàn vẹn và tối ưu hóa của wiki.

[[WiCER (Wiki-memory Compile, Evaluate, Refine)]] là một bước tiến quan trọng trong việc biên dịch tri thức cho [[Large Language Model|LLM]], và [[Streaming Knowledge Compilation]] cùng [[Online WiCER]] tiếp tục phát triển ý tưởng này để giải quyết các thách thức của thế giới thực với dữ liệu động.