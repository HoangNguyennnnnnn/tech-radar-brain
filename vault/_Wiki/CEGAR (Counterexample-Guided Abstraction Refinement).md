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
summary: "Kỹ thuật lặp lại trong kiểm chứng hình thức giúp tinh chỉnh mô hình trừu tượng dựa trên các phản ví dụ giả."
aliases: ["CEGAR"]
---

# CEGAR (Counterexample-Guided Abstraction Refinement)

CEGAR (Counterexample-Guided Abstraction Refinement) là một kỹ thuật lặp lại được sử dụng rộng rãi trong kiểm chứng hình thức (formal verification) và tổng hợp chương trình (program synthesis). Nguyên lý cơ bản của CEGAR là tinh chỉnh một mô hình trừu tượng (abstract model) mỗi khi một "phản ví dụ giả" (spurious counterexample) được tìm thấy, cho thấy sự thiếu chính xác của mô hình.

**Cơ chế hoạt động:**
1.  **Trừu tượng hóa (Abstraction):** Bắt đầu với một mô hình đơn giản hóa (trừu tượng) của hệ thống.
2.  **Kiểm chứng (Verification):** Kiểm tra mô hình trừu tượng để tìm lỗi hoặc vi phạm thuộc tính.
3.  **Phân tích phản ví dụ (Counterexample Analysis):** Nếu một phản ví dụ được tìm thấy, nó sẽ được phân tích để xác định xem nó có phải là một lỗi thực sự trong hệ thống gốc hay chỉ là một lỗi do sự trừu tượng hóa (phản ví dụ giả).
4.  **Tinh chỉnh (Refinement):** Nếu phản ví dụ là giả, mô hình trừu tượng sẽ được tinh chỉnh để trở nên chính xác hơn, loại bỏ phản ví dụ giả đó. Quá trình này lặp lại cho đến khi không còn phản ví dụ giả nào hoặc đạt được độ chính xác mong muốn.

**Ứng dụng trong AI:**
Thuật toán [[WiCER]] được lấy cảm hứng trực tiếp từ CEGAR. Trong bối cảnh của [[WiCER]]:
*   "Mô hình trừu tượng" là wiki đã biên dịch.
*   "Phản ví dụ" là các truy vấn chẩn đoán mà wiki không thể trả lời chính xác do [[Information Loss (Compilation)]].
*   "Tinh chỉnh" là quá trình [[Fact Pinning]] các sự kiện bị mất để đảm bảo chúng được bảo toàn trong các lần biên dịch tiếp theo, làm cho wiki chính xác hơn.

**Liên quan:** [[WiCER]], [[Fact Pinning]], [[Information Loss (Compilation)]].

## Cập nhật [2026-07-23]

CEGAR (Counterexample-Guided Abstraction Refinement) là một kỹ thuật kiểm chứng hình thức (formal verification) được sử dụng để kiểm tra tính đúng đắn của các hệ thống phần mềm và phần cứng. Nó hoạt động thông qua một vòng lặp lặp đi lặp lại giữa trừu tượng hóa (abstraction), kiểm tra (checking) và tinh chỉnh (refinement).

**Vòng lặp CEGAR:**
1.  **Abstraction (Trừu tượng hóa):** Tạo một mô hình trừu tượng của hệ thống, đơn giản hóa các chi tiết không cần thiết để việc kiểm tra trở nên khả thi.
2.  **Checking (Kiểm tra):** Kiểm tra mô hình trừu tượng để xem liệu nó có thỏa mãn các thuộc tính mong muốn hay không.
    *   Nếu mô hình trừu tượng thỏa mãn thuộc tính, thì hệ thống gốc cũng có thể thỏa mãn (nếu trừu tượng hóa là bảo thủ).
    *   Nếu mô hình trừu tượng vi phạm thuộc tính, nó sẽ tạo ra một "counterexample" (ví dụ phản bác).
3.  **Refinement (Tinh chỉnh):**
    *   Kiểm tra "counterexample" trên hệ thống gốc.
    *   Nếu "counterexample" là thật (spurious), tức là nó không phải là lỗi trong hệ thống gốc mà là do sự trừu tượng hóa quá mức, thì mô hình trừu tượng sẽ được tinh chỉnh (refine) để chính xác hơn ở khu vực gây ra lỗi.
    *   Nếu "counterexample" là thật (real), tức là nó chỉ ra một lỗi thực sự trong hệ thống gốc, thì lỗi đó được báo cáo.

Vòng lặp này tiếp tục cho đến khi thuộc tính được chứng minh là đúng hoặc một lỗi thực sự được tìm thấy.

**Liên quan đến [[Streaming Knowledge Compilation]] và [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]:**
*   **Cảm hứng cho [[WiCER (Wiki-memory Compile, Evaluate, Refine)]]:** Thuật toán [[WiCER (Wiki-memory Compile, Evaluate, Refine)]] được lấy cảm hứng từ vòng lặp CEGAR (Counterexample-Guided Abstraction Refinement). Trong [[WiCER]], việc biên dịch wiki là bước trừu tượng hóa, đánh giá bằng câu hỏi là bước kiểm tra, và chẩn đoán các sự kiện thiếu (missing facts) từ các lỗi QA (counterexample) là bước tinh chỉnh.
*   **Mở rộng sang [[Predictive CEGAR]]:** [[Streaming Knowledge Compilation]] và [[Online WiCER]] mở rộng mô hình CEGAR (Counterexample-Guided Abstraction Refinement) phản ứng này thành [[Predictive CEGAR]]. Thay vì chờ đợi các "counterexample" (lỗi QA) để chẩn đoán các khoảng trống tri thức, [[Predictive CEGAR]] sử dụng [[Materiality Signal (ϕt)]] để dự đoán và chủ động ghim thông tin quan trọng, chuyển từ chẩn đoán phản ứng sang tinh chỉnh chủ động, dựa trên dự đoán.

CEGAR (Counterexample-Guided Abstraction Refinement) cung cấp một khuôn khổ mạnh mẽ cho việc kiểm chứng và tinh chỉnh, và các nguyên tắc của nó đã được áp dụng sáng tạo để giải quyết các thách thức trong việc quản lý tri thức cho [[Large Language Model|LLM]] trong các môi trường động.