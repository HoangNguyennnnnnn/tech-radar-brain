---
source_count: 1
sources:
- '[[2026-07-23_260507068_WiCER|2026-07-23 260507068 WiCER]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-23'
summary: "Cơ chế trong thuật toán WiCER giúp ghim các sự kiện quan trọng để đảm bảo chúng được bảo toàn qua các vòng lặp biên dịch, khắc phục mất mát thông tin."
aliases: []
---

# Fact Pinning

Fact Pinning là một cơ chế được sử dụng trong thuật toán [[WiCER]] để đảm bảo rằng các sự kiện hoặc thông tin quan trọng đã bị mất trong quá trình biên dịch ban đầu được bảo toàn trong các lần biên dịch tiếp theo.

**Cơ chế hoạt động:**
Sau khi [[WiCER]] đánh giá một wiki đã biên dịch (thường thông qua các truy vấn chẩn đoán) và xác định các "dropped facts" (sự kiện bị bỏ qua) do [[Information Loss (Compilation)]], các sự kiện này sẽ được "ghim" (pinned). Điều này có nghĩa là chúng được đánh dấu hoặc ưu tiên đặc biệt để trình biên dịch [[Large Language Model]] phải giữ lại chúng trong các vòng lặp biên dịch sau đó.

**Mục tiêu:**
Mục tiêu chính của Fact Pinning là khắc phục [[Information Loss (Compilation)]] và đóng [[Compilation Gap]], từ đó cải thiện đáng kể chất lượng và độ tin cậy của wiki đã biên dịch cho [[Full-context KV cache inference]].

**Hiệu quả:**
Nghiên cứu về [[WiCER]] đã chứng minh rằng "chẩn đoán có mục tiêu" (targeted diagnosis) kết hợp với Fact Pinning là yếu tố chính thúc đẩy lợi ích về chất lượng (+0.95 điểm trên thang điểm 1-5 so với biên dịch mù quáng), chứ không phải chỉ là "ghim chung chung" (generic pinning) (+0.16 điểm). Điều này nhấn mạnh tầm quan trọng của việc xác định chính xác thông tin nào cần được bảo toàn.

**Liên quan:** [[WiCER]], [[Compilation Gap]], [[Information Loss (Compilation)]], [[Full-context KV cache inference]], [[Large Language Model]], [[LLM-as-Judge Evaluation]].

## Liên quan
- [[State-aware Marginal Regret Scorer]]
- [[Online WiCER]]