---
type: concept
aliases:
- Mô hình Thế giới-Hành động
- WAM
- World-Action Model
summary: World-Action Model (WAM) là mô hình sinh duy nhất vừa dự đoán quan sát tương
  lai (như world model) vừa sinh hành động (quỹ đạo/điều khiển), dùng dự đoán tương
  lai làm nền cho hành động.
tags:
- type/concept
- auto-concept
sources:
- 2026-10-04_arxiv_260803244_UniNav_A_Unified_World-Action_
- 2026-10-04_arxiv_260903602_SV-WAM_An_Efficient_Surround-V
updated: '2026-12-06'
status: draft
source_count: 2
---

# World-Action Models

**World-Action Model (WAM)** là mô hình sinh (generative) **hợp nhất** hai việc mà trước đây do hai loại mô hình riêng đảm nhận: dự đoán quan sát tương lai (việc của *world model*) và sinh hành động (việc của *policy*), trong cùng một mạng và cùng một quá trình khử nhiễu (denoising). Các WAM hiện tại thường theo đuổi hai phương pháp chính: **imagine-then-execute** (tưởng tượng trước khi thực thi) hoặc **joint video–action modeling** (mô hình hóa đồng thời video và hành động), trong đó việc dự đoán video tương lai trong vòng lặp suy luận có thể gây ra độ trễ đáng kể.

## Vấn đề WAM giải quyết

Hai hướng trước đó đều có điểm yếu ([UniNav](https://arxiv.org/abs/2608.03244)):
- **Policy-only** (GNM, ViNT, NoMaD): ánh xạ thẳng lịch sử quan sát + ảnh mục tiêu → quỹ đạo waypoint. Hiệu quả nhưng thiếu "nhìn trước" (visual foresight), nên khó diễn giải và không dựa được vào thay đổi hình học dự kiến.
- **World model có điều kiện hành động** (vd NWM): sinh video rollout cho từng chuỗi hành động ứng viên rồi chọn cái nào "tưởng tượng" ra kết quả gần mục tiêu nhất — nhìn trước được nhưng phải lập kế hoạch bằng rollout tốn kém.

Trong lái xe tự hành, world model cho planner biểu diễn có tính đến tương lai, nhưng sinh video tương lai lúc suy luận rất tốn kém nên nhiều planner chỉ dùng **một camera trước** — bỏ sót xe ở điểm mù hai bên/phía sau khi chuyển làn, nhập làn, rẽ ([[[SV-WAM]]](https://arxiv.org/abs/2609.03602)). Việc thiếu vắng thông tin từ các góc nhìn bao quanh khiến các hệ thống này không thể đánh giá đầy đủ các mối nguy hiểm tiềm ẩn trong không gian ba chiều trong các thao tác như đổi làn, nhập làn hay rẽ.

## Cơ chế chung

- **Một [[Transformer (deep learning)|transformer]], một quá trình khuếch tán (diffusion):** token hình ảnh tương lai và token hành động được khử nhiễu **chung**, nên dự đoán tương lai và sinh hành động chia sẻ biểu diễn.
- **Dự đoán tương lai làm giám sát dày đặc (dense supervision)** cho việc học hành động — kể cả khi lúc chạy thật không cần xuất video.
- **Bỏ nhánh video khi triển khai:** hai paper đều có chế độ chỉ-hành-động để đạt độ trễ thấp, nhờ thiết kế sao cho token hành động không phụ thuộc token video tương lai.

## Hai hiện thực tiêu biểu

| | UniNav (điều hướng bằng hình ảnh) | SV-WAM (lái xe end-to-end) |
|---|---|---|
| Đầu vào | Khung hình lịch sử + ảnh mục tiêu; thêm *camera token* nhận biết hình học | Đủ **6 camera** xung quanh (surround-view) |
| Đầu ra | Quan sát tương lai + quỹ đạo waypoint liên tục | Hành động/quỹ đạo lái; video tương lai chỉ dùng khi huấn luyện |
| Chế độ nhanh | **UniNav-Fast** bỏ token ảnh tương lai: suy luận 1 bước, độ trễ **0.1s**, không giảm độ chính xác đáng kể. **UniNav-Full** dự đoán cả quan sát tương lai diễn giải được lẫn quỹ đạo | **Action-centered causal mask** chặn token hành động nhìn sang token video tương lai → bỏ hẳn nhánh video lúc triển khai |
| Dữ liệu | Huấn luyện cả dữ liệu có nhãn quỹ đạo lẫn **video không nhãn** waypoint | — |
| Bổ sung | — | **Bộ điều chuẩn tuân thủ vùng lái được (DAC)** khả vi: phạt góc khung xe tiến sát/vượt biên vùng lái |
| Kết quả | ATE tốt nhất trên cả 4 benchmark thực: giảm **3.7%** (RECON), **24.7%** (SaCSoN), **18.2%** (GO Stanford), **6.8%** (SCAND) so với baseline mạnh nhất | **91.0 EPDMS** trên NAVSIMv2 (closed-loop), **342 ms** trên một GPU NVIDIA H20; zero-shot sang nuScenes với L2 trung bình **0.89 m** |

Ablation của [[SV-WAM]] cho thấy giá trị của giám sát bằng video tương lai: đồng huấn luyện future-video nâng EPDMS từ **83.1 → 87.7**; thêm DAC lên **90.1** (chỉ số DAC **95.6 → 98.6**, ít vi phạm vùng lái hơn); fine-tune cuối đạt **91.0**.

## Liên quan
- [[UniNav-Full]]
- [[UniNav]]
- [[UniNav — Bảng số liệu (nguồn)]]
- [[World-Action Models — Bảng số liệu (nguồn)]]
- [[Thị giác Máy tính]]
- [[NVIDIA]]
- [[NAVSIM]]
- [[nuScenes]]
- [[EPDMS]]
- [[LQR]]