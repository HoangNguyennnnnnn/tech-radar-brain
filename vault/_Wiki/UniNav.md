---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
summary: "UniNav là mô hình khuếch tán hành động-địa cầu thống nhất cho điều hướng hình ảnh mục tiêu bằng cách đồng thời dự đoán tương lai và waypoint."
aliases: ["Unified World-Action Diffusion Model", "UniNav Model"]
---

# UniNav

**UniNav** là một mô hình khuếch tán hành động-địa cầu thống nhất (unified world-action diffusion model) được thiết kế cho nhiệm vụ điều hướng hình ảnh mục tiêu (image-goal navigation). Hệ thống này đồng thời dự đoán quan sát tương lai và đường đi [[Waypoint tokens]] liên tục thông qua một quá trình khuếch tán duy nhất, cho phép tối ưu hóa đồng thời cả nhận thức thế giới và khả năng ra quyết định của [[AI Agent]].

## Kiến trúc và Cơ chế Thống nhất

UniNav thiết lập quá trình điều hướng như một quá trình khuếch tán chung (joint diffusion process) trên các quan sát hình ảnh tương lai, quỹ đạo điểm mốc (waypoint trajectories) và hình học camera. Mô hình được khởi tạo từ backbone là video diffusion transformer Wan2.1-T2V-1.3B đã được tiền huấn luyện.

Cấu trúc của UniNav dựa trên một chuỗi token không đồng nhất bao gồm:
*   Các token hình ảnh tương lai.
*   Các [[Waypoint tokens]] (token quỹ đạo).
*   Các [[Geometry-aware camera tokens]] (token hình học camera).
*   Các token điều kiện lịch sử và mục tiêu.
*   Các token thanh ghi (register tokens) có thể học được.

Trong quá trình huấn luyện, các biểu diễn hình ảnh, quỹ đạo và camera bị nhiễu được khử nhiễu chung dưới một [[Unified Flow-Matching Objective]] thống nhất. Việc mô hình hóa đồng thời động lực học hình ảnh tương lai và hành động waypoint giúp cải thiện đáng kể khả năng dự đoán trong các thiết lập điều hướng thực tế đa dạng.

## Mục tiêu Huấn luyện và Công thức Toán học

UniNav thực hiện denoise đồng thời các token video tương lai, camera và quỹ đạo dựa trên ba mục tiêu thành phần: $\mathcal{L}_{\mathrm{vid}}$, $\mathcal{L}_{\mathrm{cam}}$ và $\mathcal{L}_{\mathrm{traj}}$. Mô hình dự đoán một quỹ đạo waypoint cục bộ dài $K$ bước và các quan sát egocentric tương lai $I_{t+1:t+K}$ theo công thức:

\[ \mathbf{a}_{t+1:t+K}\in\mathbb{R}^{K\times 3} \]

Trong đó, mỗi waypoint $\hat{\mathbf{a}}_{t+k}$ được định nghĩa bởi dịch chuyển tương đối và thay đổi góc quay yaw trong khung tọa độ cục bộ của robot:

\[ \hat{\mathbf{a}}_{t+k}=(\Delta x_{t+k},\Delta y_{t+k},\Delta\psi_{t+k}) \]

Một điểm đặc biệt trong kiến trúc là kỹ thuật denoising token camera có ý thức hình học ([[Geometry-aware camera tokens]]). Kỹ thuật này truyền cấu trúc 3D từ một mô hình nền tảng geometry cố định vào biểu diễn world‑action chung, giúp tăng cường độ chính xác cho các dự đoán không gian.

## Biến thể và Hiệu năng

UniNav hỗ trợ hai chế độ vận hành chính, cho phép linh hoạt giữa độ chính xác và tốc độ thực thi. Mô hình cũng hỗ trợ suy luận chỉ thực hiện hành động (action-only inference) bằng cách bỏ qua các token hình ảnh tương lai để tiết kiệm tài nguyên tính toán.

| Biến thể | Đặc điểm chính | Hiệu năng |
| :--- | :--- | :--- |
| [[UniNav-Full]] | Sử dụng đầy đủ các token hình ảnh và hành động | Đạt cải thiện hiệu năng nhất quán trên các benchmark công cộng |
| [[UniNav-Fast]] | Tối ưu hóa tốc độ suy luận | Duy trì hiệu năng vượt trội so với các phương pháp hiện có |

Chi tiết về các kết quả thử nghiệm có thể tham khảo tại [[UniNav — Bảng số liệu (nguồn)]].

## Chiến lược Huấn luyện và Hạn chế

UniNav áp dụng chiến lược huấn luyện hỗn hợp, kết hợp giữa dữ liệu điều hướng có gắn nhãn đường đi và dữ liệu video-only (không có chú thích waypoint). Phương pháp này cho phép mô hình tận dụng trải nghiệm thị giác dị thể từ các nguồn video lớn mà không cần chi phí gán nhãn hành động cho mọi chuỗi dữ liệu. Các thông số chi tiết được quy định trong [[UniNav — Cấu hình huấn luyện]].

Mặc dù mạnh mẽ trong việc dự đoán quỹ đạo cục bộ tầm ngắn (short-horizon local waypoint prediction), UniNav hiện tại vẫn tồn tại hạn chế là chưa giải quyết rõ ràng việc lập kế hoạch tầm dài (long-horizon planning) trong các môi trường phức tạp quy mô lớn.

## Liên quan
- [[World-Action Models]]