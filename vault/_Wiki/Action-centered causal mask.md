---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["mặt nạ nhân quả tập trung vào hành động"]
summary: "Cơ chế action-centered causal mask ngăn token hành động chú ý đến token video tương lai trong quá trình khử nhiễu đồng thời."
---

# Action-centered causal mask

Mặt nạ nhân quả tập trung vào hành động ngăn token hành động chú ý đến token video tương lai trong khử nhiễu đồng thời.

## Cơ chế hoạt động và Suy luận

Action-centered causal mask (mặt nạ nhân quả tập trung vào hành động) là cơ chế ngăn cản các token hành động (action tokens) chú ý đến các token video tương lai (future-video tokens) trong quá trình khử nhiễu đồng thời (joint action-video denoising). 

Cơ chế này chặn trực tiếp sự phụ thuộc attention của action tokens vào future-video tokens nhằm mục đích tối ưu hóa quy trình suy luận của hệ thống [[SV-WAM]] và [[World-Action Models|World-Action Model]].