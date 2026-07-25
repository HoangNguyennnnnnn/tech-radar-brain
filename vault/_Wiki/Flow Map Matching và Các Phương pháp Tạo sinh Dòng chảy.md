---
source_count: 1
sources:
- '[[2026-07-24_ImprovedMeanFlow|2026-07-24 ImprovedMeanFlow]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Flow Map Matching và Các Phương pháp Tạo sinh Dòng chảy

- Type: Tổng quan lý thuyết / Phương pháp học dòng chảy (Theoretical Overview / Flow-based Methods)
- Summary: Tổng hợp các phương pháp hồi quy trường dòng chảy, từ [[Flow Matching]], [[Consistency Models]], cho đến [[MeanFlow]] và AlphaFlow.
- Aliases: Flow Map Matching, Consistency Trajectory Models, Shortcut Models, IMM

## Phân loại Các Phương pháp Dòng chảy và Hồi quy Quỹ đạo
Quá trình phát triển các mô hình tạo sinh nhanh (fastforward models) chứng kiến sự ra đời của nhiều kỹ thuật rút ngắn đường dẫn ODE/SDE:
- **[[Consistency Models]]**: Định hình quá trình như một bước nhảy từ mốc thời gian trung gian trực tiếp đến điểm kết thúc của quỹ đạo.
- **Consistency Trajectory Models**: Hướng tới học quỹ đạo giữa bất kỳ hai mốc thời gian nào dựa trên việc giải tường minh ODE/SDE trong quá trình huấn luyện.
- **Flow Map Matching**: Thực hiện hồi quy đạo đạo hàm bậc không và bậc nhất của các trường dòng chảy.
- **Shortcut Models**: Xây dựng dựa trên mối quan hệ giữa hai mốc thời gian và điểm trung điểm của chúng.
- **IMM**: Tận dụng khớp moment (Inductive moment matching) ở các mốc thời gian khác nhau.
- **Mean-Flow** và **[[improved MeanFlow (iMF)]]**: Định dạng và tham số hóa vận tốc trung bình qua hai thời điểm tùy ý $r$ và $t$.
- **AlphaFlow**: Phân rã mục tiêu của [[MeanFlow]] và áp dụng lịch trình để nội suy từ [[Flow Matching]] sang [[MeanFlow]].
- **Decoupled MeanFlow**: Tinh chỉnh các mô hình [[Flow Matching]] đã được huấn luyện sẵn thành MeanFlow bằng cách điều kiện hóa các block cuối trên mốc thời gian thứ hai.
- **CMT**: Đưa vào quá trình huấn luyện trung gian sử dụng các mục tiêu hồi quy tường minh cố định được cung cấp bởi mô hình [[Flow Matching]] tiền huấn luyện trước khi chuyển sang các mô hình fastforward.

Các công trình nghiên cứu nền tảng liên quan bao gồm [[Attention Is All You Need]] của Ashish Vaswani et al. (NeurIPS, 2017), cùng các nghiên cứu SOTA gần đây như Jetformer của Michael Tschannen, André Susano Pinto, và Alexander Kolesnikov (ICLR, 2025), Ddt của Shuai Wang et al. (2025), Transition models của Zidong Wang et al. (2025), Reconstruction vs. generation của Jingfeng Yao et al. (CVPR, 2025), Randomized autoregressive của Qihang Yu et al. (ICCV, 2025), Representation alignment của Sihyun Yu et al. (ICLR, 2025), Root mean square layer normalization của Biao Zhang và Rico Sennrich (NeurIPS, 2019), Alphaflow của Huijie Zhang et al. (2025), Diffusion transformers with representation autoencoders của Boyang Zheng et al. (2025), và Inductive moment matching của Linqi Zhou et al. (ICML, 2025).

## Liên quan
- [[ImageNet và Các Tài liệu Tham khảo Liên quan]]
- [[Các Mô hình Quỹ đạo và Dòng chảy Sinh ra Khác]]
- [[Flow Matching và Các Biến Thể Tạo Sinh]]
- [[Improved MeanFlow (iMF)]]