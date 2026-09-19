---
source_count: 3
sources:
- '[[Transformer_deep_learning|Wikipedia: Transformer (deep learning)]]'
- 00_Inbox\2026-06-23_Everything_a_Senior_Engineer_Needs_to_Kn.md
- 00_Inbox\Transformer_deep_learning.md
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Kiến trúc mạng nơ-ron sử dụng bộ định tuyến để điều hướng token đến các chuyên gia phù hợp, giúp mở rộng tham số mà không tăng chi phí tính toán."
aliases: ["MoE"]
---

# Mixture of Experts

**Mixture of Experts (MoE)** là một kỹ thuật thiết kế kiến trúc mạng nơ-ron áp dụng hiệu quả trong các mô hình [[Transformer (deep learning)]], giúp mở rộng quy mô tham số mà không làm tăng tuyến tính chi phí tính toán.

## Cơ chế hoạt động
Thay vì kích hoạt toàn bộ mạng nơ-ron cho mỗi token, MoE sử dụng một bộ định tuyến (Router) để điều hướng từng token đến một nhóm nhỏ các chuyên gia phù hợp nhất (top-k experts - các mạng con chuyên biệt). Nhờ đó, chỉ một phần nhỏ tham số được kích hoạt cho mỗi token tại một thời điểm.

## Số liệu cấu hình thực tế
*   **Mixtral 8x7B:** Tổng số tham số là 47B (total params), nhưng chỉ có 13B tham số thực sự kích hoạt (active params) cho mỗi token.
*   **DeepSeek-V3:** Tổng số tham số khổng lồ lên tới 671B (total params), nhưng chỉ kích hoạt 37B tham số (active params) cho mỗi token.

## Liên quan
- [[Transformer (deep learning)]]

## Nguồn
- Sidwyn Koh (Path to Staff, 06/2026)