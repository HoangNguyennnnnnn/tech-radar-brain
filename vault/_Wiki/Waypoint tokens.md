---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
aliases: ["Token điểm mốc"]
summary: "Waypoint tokens là các token biểu diễn quỹ đạo cục bộ trong mô hình UniNav thông qua việc chiếu điểm mốc vào không gian ẩn transformer."
---

# Waypoint tokens

Các token biểu diễn quỹ đạo cục bộ trong mô hình [[UniNav]] thông qua việc chiếu các điểm mốc vào không gian ẩn của transformer.

## Biểu diễn Quỹ đạo
Trong [[UniNav]], một quỹ đạo cục bộ $K$ bước được đại diện bởi $K$ token điểm mốc liên tục. Mỗi điểm mốc này được chiếu vào không gian ẩn (latent space) của transformer thông qua một mạng MLP theo công thức:
\[\mathbf{h}_{\mathrm{traj},k}=\mathrm{MLP}_{\mathrm{traj}}(\mathbf{z}_{\mathrm{traj},k})\]

## Cấu trúc Chuỗi Token Thống nhất
Waypoint tokens ($\mathbf{h}_{\mathrm{traj}}$) được tích hợp vào một cấu trúc chuỗi token hoàn chỉnh (Unified token sequence) theo thứ tự sắp xếp sau:
$[\mathbf{h}_{\mathrm{cam}}\mid\mathbf{h}_{\mathrm{pred}}\mid\mathbf{h}_{\mathrm{traj}}\mid\mathbf{h}_{\mathrm{hist}}\mid\mathbf{h}_{\mathrm{goal}}\mid\mathbf{h}_{\mathrm{reg}}]$
Trong đó, $\mathbf{h}_{\mathrm{cam}}$ đại diện cho các [[Geometry-aware camera tokens]].

## Cơ chế Điều phối và Mã hóa Vị trí
Để quản lý sự tương tác giữa các thành phần trong chuỗi, mô hình áp dụng các kỹ thuật sau:
- **Register tokens ($\mathbf{h}_{\mathrm{reg}}$):** Các token thanh ghi này được sử dụng để tạo điều kiện cho việc trao đổi thông tin toàn cục giữa các loại token không đồng nhất.
- **Positional encoding:** Nhằm tránh việc áp đặt các tọa độ không gian nhân tạo lên các token phi hình ảnh, các token quỹ đạo, camera và thanh ghi đều được gán mã hóa vị trí đồng nhất (identity positional encodings).