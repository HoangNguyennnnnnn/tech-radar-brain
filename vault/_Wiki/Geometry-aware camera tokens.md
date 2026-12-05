---
type: concept
tags:
- type/concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
updated: '2026-12-06'
status: draft
source_count: 1
aliases:
- '- Camera tokens'
summary: "Kỹ thuật tích hợp token camera vào không gian tiềm ẩn của UniNav sử dụng hàm mất mát hình học để cải thiện dự đoán waypoint."
---

# Geometry-aware camera tokens

Kỹ thuật tích hợp token camera vào không gian tiềm ẩn của UniNav, sử dụng hàm mất mát hình học để bảo tồn cấu trúc nhận thức camera và cải thiện độ chính xác dự đoán quỹ đạo (waypoint) mà không cần quan sát tương lai.

**Aliases:**
- Camera tokens
- Geometry-aware tokens
- Camera-token denoising

## Định nghĩa và Vai trò

Trong kiến trúc [[UniNav]], **geometry-aware camera tokens** là các biểu diễn vector trong không gian tiềm ẩn (latent space) được thiết kế để mã hóa thông tin hình học liên quan đến vị trí và hướng của camera. Khác với các token ngữ nghĩa thuần túy, các token này đóng vai trò cầu nối giữa dữ liệu thị giác và hành động điều khiển, cho phép mô hình duy trì sự nhất quán về không gian 3D khi dự đoán các [[Waypoint tokens]].

Mục tiêu cốt lõi của việc sử dụng camera tokens là bảo tồn cấu trúc hình học nhận biết camera (camera-aware geometric structure). Để đạt được điều này, UniNav áp dụng một cơ chế **camera-token denoising**, nơi mô hình học cách khôi phục hoặc dự đoán trạng thái camera từ các tín hiệu nhiễu, từ đó tăng cường khả năng tổng quát hóa của mô hình trong các nhiệm vụ điều hướng.

## Hàm mất mát Camera (Camera Loss)

Để đảm bảo các camera tokens phản ánh đúng thực tế hình học, UniNav sử dụng một hàm mất mát phụ trợ (auxiliary loss) cụ thể. Hàm mất mát token camera $\mathcal{L}_{\mathrm{cam}}$ được định nghĩa bằng chuẩn Euclid bậc hai (L2 norm) giữa giá trị dự đoán của mô hình và giá trị thực tế (ground-truth):

\[
\mathcal{L}_{\mathrm{cam}}=\left\|v_{\theta,\mathrm{cam}}(\mathbf{z},\sigma)-\mathbf{u}_{\mathrm{cam}}\right\|_{2}^{2}
\]

Trong đó:
- $v_{\theta,\mathrm{cam}}(\mathbf{z},\sigma)$ là đầu ra dự đoán của mô hình (với tham số $\theta$) dựa trên vector tiềm ẩn $\mathbf{z}$ và mức nhiễu $\sigma$.
- $\mathbf{u}_{\mathrm{cam}}$ là vector camera thực tế (ground-truth).

Hàm mất mát này đóng vai trò như một ràng buộc hình học, ngăn chặn sự trôi dạt (drift) của các token camera trong quá trình huấn luyện, đảm bảo rằng thông tin không gian được bảo toàn khi mô hình thực hiện các bước suy luận.

## Hiệu suất và Đánh giá Thực nghiệm

Hiệu quả của việc tích hợp geometry-aware camera tokens được đánh giá thông qua các chỉ số ATE (Absolute Trajectory Error) và RPE (Relative Pose Error) trên benchmark RECON. Các kết quả cho thấy sự khác biệt rõ rệt giữa các biến thể kiến trúc:

| Biến thể kiến trúc | ATE (RECON) | RPE (RECON) | Ghi chú |
| :--- | :---: | :---: | :--- |
| **UniNav (Camera-token denoising)** | **0.314** | **0.121** | Thiết kế mặc định, khả dụng trong suy luận thực tế. |
| UniNav (No Camera Tokens) | 0.321 | 0.125 | Mô hình cơ sở không có token camera. |
| UniNav (No Camera Denoising + Video-only) | 0.330 | 0.125 | Thêm dữ liệu video-only nhưng không có denoising camera. |
| Clean camera-token conditioning (Oracle) | 0.299 | 0.102 | Thiết lập lý tưởng, không khả dụng trong thực tế. |

### Phân tích chi tiết

1.  **Cải thiện so với mô hình không có camera tokens:**
    Thiết kế camera-token denoising của [[UniNav]] đạt ATE 0.314 và RPE 0.121 trên RECON. So với mô hình không có camera tokens (ATE 0.321, RPE 0.125), việc sử dụng geometry-aware camera tokens giúp giảm thiểu sai số tuyệt đối và tương đối. Điểm quan trọng là cải thiện này đạt được **mà không cần quan sát tương lai** ở thời điểm suy luận, làm cho mô hình phù hợp với các ứng dụng thời gian thực.

2.  **Giới hạn của điều kiện hóa sạch (Clean conditioning):**
    Một biến thể sử dụng **clean camera-token conditioning** (điều kiện hóa bằng các token camera sạch, không nhiễu) đạt kết quả tốt nhất với ATE 0.299 và RPE 0.102. Tuy nhiên, đây là một thiết lập **oracle** (lý tưởng hóa) vì nó yêu cầu trích xuất các token camera từ các khung hình tương lai đúng (ground-truth). Trong suy luận thực tế, các khung hình tương lai chưa tồn tại, do đó thiết lập này không khả dụng và chỉ dùng làm mốc tham chiếu trên (upper bound) cho hiệu suất tiềm năng.

3.  **Hạn chế của giám sát video-only:**
    Khi loại bỏ cơ chế camera-token denoising và thay thế bằng việc thêm dữ liệu video-only (giám sát dự đoán hình ảnh đơn thuần), hiệu suất dự đoán waypoint không được cải thiện mà thậm chí giảm nhẹ. Cụ thể, ATE tăng lên $0.009$ (từ 0.321 lên 0.330) trong khi RPE giữ nguyên ở 0.125. Kết quả này cho thấy rằng việc chỉ giám sát dự đoán hình ảnh (image prediction) không chuyển giao hiệu quả sang nhiệm vụ dự đoán quỹ đạo (waypoint prediction). Điều này khẳng định tầm quan trọng của việc mã hóa thông tin hình học một cách có cấu trúc thông qua camera tokens thay vì chỉ dựa vào tái tạo pixel.

## Mối liên hệ với các thành phần khác

-   **[[UniNav]]:** Geometry-aware camera tokens là một thành phần kiến trúc cốt lõi giúp UniNav đạt được hiệu suất cao trong điều hướng tự động.
-   **[[Waypoint tokens]]:** Camera tokens hỗ trợ việc dự đoán chính xác hơn các waypoint bằng cách cung cấp ngữ cảnh không gian ổn định.
-   **[[Unified Flow-Matching Objective]]:** Hàm mất mát camera $\mathcal{L}_{\mathrm{cam}}$ thường được kết hợp với các mục tiêu flow-matching chính trong quá trình tối ưu hóa tổng thể của mô hình.
-   **[[UniNav — Bảng số liệu (nguồn)]]:** Các chỉ số ATE và RPE nêu trên được trích xuất từ bảng số liệu chi tiết của UniNav.

## Tham khảo

-   UniNav: A Unified [[World-Action Models|World-Action Model]] for Navigation (arXiv:260803244)