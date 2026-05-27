---
created: 2026-05-21
tags: [type/concept, domain/ai-orchestration, tool/langchain]
status: evergreen
confidence: medium
related: ["[[AI_Orchestration]]", "[[Agent_Design]]"]
last_reviewed: 2026-05-26
---
# LangGraph

## Định nghĩa
Thư viện mô hình hoá luồng agent dưới dạng đồ thị có trạng thái (stateful graph): node là bước xử lý, edge là điều kiện chuyển tiếp; hỗ trợ cycle và checkpoint.

## Vì sao quan trọng
So với chuỗi tuyến tính, mô hình graph cho phép vòng lặp, rẽ nhánh có điều kiện và khôi phục state — đúng nhu cầu của orchestration thực tế.

## Liên kết
- Hiện thực hoá [[AI_Orchestration]]
- Nơi triển khai [[Agent_Design]]
