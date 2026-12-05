---
type: concept
tags:
- type/concept
sources:
- 2026-09-20_arxiv_230906180_Efficient_Memory_Management_fo
updated: '2026-12-06'
status: draft
source_count: 1
summary: "OLLA là kỹ thuật tối ưu hóa thời gian sống và vị trí tensor nhằm giảm phân mảnh bộ nhớ nhưng không hỗ trợ quản lý block tinh."
aliases: []
---

# OLLA

Kỹ thuật tối ưu hóa thời gian sống và vị trí của tensor nhằm giảm phân mảnh bộ nhớ, nhưng không hỗ trợ quản lý block cấp độ tinh và phục vụ trực tuyến.

## Cơ chế Tối ưu hóa Tensor và Quản lý Bộ nhớ

OLLA là một giải pháp quản lý bộ nhớ được thiết kế nhằm giảm phân mảnh bộ nhớ trong quá trình xử lý mô hình. Kỹ thuật này tập trung can thiệp vào hai khía cạnh cốt lõi của tensor:
- **Thời gian sống (Lifetime):** Quản lý và tính toán chính xác chu kỳ tồn tại của tensor trong suốt tiến trình tính toán.
- **Vị trí (Location/Placement):** Tối ưu hóa sơ đồ sắp xếp và phân bổ vị trí lưu trữ của các tensor trong không gian bộ nhớ.

Việc phối hợp tối ưu hai yếu tố này giúp giảm thiểu tình trạng phân mảnh bộ nhớ hiệu quả.

## Hạn chế Kỹ thuật và Phạm vi Triển khai

Dù mang lại hiệu quả trong việc cắt giảm phân mảnh bộ nhớ, OLLA có những giới hạn đặc thù về mặt kiến trúc:
- **Quản lý block:** OLLA không thực hiện quản lý bộ nhớ ở cấp độ block tinh (fine-grained block-level management).
- **Khả năng phục vụ:** Kỹ thuật này không hỗ trợ cơ chế phục vụ trực tuyến (online serving), khiến nó không phù hợp cho các kịch bản triển khai trong hệ thống [[LLM Serving]] thời gian thực.