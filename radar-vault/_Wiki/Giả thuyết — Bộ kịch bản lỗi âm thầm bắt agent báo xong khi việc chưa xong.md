---
conjecture_id: cj-54493e
conjecture_mode: transfer
conjecture_pair: Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ||Radar
  — Khung thế giới và mô hình hành động thế giới trong robot
conjecture_status: đề-xuất
elo: 1018.2
matches: 1
scores:
  evidence: 0.55
  feasibility: 1.0
  impact: 0.75
  momentum: 0.812
  novelty: 0.5
  testability: 0.75
source_count: 7
sources:
- 2026-12-09_radar_RoT-WAM_Refinement_of_Transiti
- 2026-12-09_radar_Scaling_Quadruped_World_Models
- 2026-12-09_radar_Sensorimotor_World_Models_Perc
- 2026-12-09_radar_StateWAM_Persistent_World_Stat
- 2026-12-09_radar_Watching_the_Demo_or_Ignoring_
- 2026-12-09_radar_WorldTruth_Benchmarking_Failur
- 2026-12-15_radar_When_Local_Progress_Misleads_R
status: draft
tags:
- type/conjecture
test_weeks: 2.0
triage: 0.764
type: note
updated: '2026-12-18'
---

# Giả thuyết — Bộ kịch bản lỗi âm thầm bắt agent báo xong khi việc chưa xong

> [!note] Giả thuyết CHƯA kiểm chứng — gợi ý để người duyệt, không phải kết luận
> Sinh bởi conjecture engine: dịch một kết quả đã có ở lĩnh vực khác sang vấn đề này. Điểm sàng lọc
> 0.76; thứ hạng cuối theo đấu cặp ở [[Bảng giả thuyết]].

## Giả thuyết
Ở robot, WorldTruth dựng 506 kịch bản lỗi để đo xem mô hình thế giới có 'tưởng thất bại là thành công' không. Nếu dựng bộ kịch bản tương ứng cho agent gọi công cụ — lệnh chạy 'thành công' nhưng kết quả sai (ghi nhầm file, API trả rỗng, test qua vì không chạy gì) — rồi dùng nó để đo và thêm bước kiểm kết quả, thì số lần agent báo xong khi việc chưa xong giảm ít nhất 30% mà tỉ lệ hoàn thành đúng không giảm quá 5 điểm.

## Phép dịch A → B
- Kết quả đã có (A): Khung đánh giá WorldTruth thiết lập 506 kịch bản lỗi nhằm kiểm tra tính trung thực của mô hình thế giới (World Models), khắc phục hiện tượng mô phỏng sai hành động thất bại thành thành công.
- Vấn đề đích (B): Một hành động thực thi thành công nhưng sai kết quả cũng khiến mô hình ngộ nhận là đã xong công việc.

| Ở A | Tương ứng ở B |
|---|---|
| mô hình thế giới của robot | agent gọi công cụ |
| hành động thất bại bị mô phỏng thành thành công | lệnh chạy không lỗi nhưng kết quả sai bị coi là xong |
| 506 kịch bản lỗi (WorldTruth) | bộ tác vụ chèn lỗi âm thầm |
| độ trung thực khi thất bại | tỉ lệ báo xong sai |

**Phép dịch hỏng nếu:** Agent báo xong sai chủ yếu vì không đọc kết quả công cụ (lỗi mà ToolFailBench đã đo), không phải vì nhầm thành công cục bộ — khi đó phải sửa cách dùng kết quả, bộ kịch bản lỗi không giúp thêm.

## Vì sao có thể đúng
Hai lỗi cùng một gốc: tín hiệu thành công cục bộ (lệnh chạy không báo lỗi) bị coi là đạt mục tiêu. Nguồn trong vault cho thấy ức chế 'hướng hoàn thành' trong mô hình giảm tuyên bố hoàn thành ẩu; cái còn thiếu là một bộ ca thất bại âm thầm có hệ thống để đo và hiệu chỉnh — đúng việc WorldTruth làm cho robot.

## Ai quan tâm
Đội triển khai agent lập trình và vận hành, nhà cung cấp nền tảng agent, người dùng agent hằng ngày.

## Giá trị nếu đúng
Mỗi lần agent báo 'xong' sai, người dùng mất công kiểm lại hoặc lỗi lọt vào sản phẩm. Ước tính theo giả định (cần đo thật): một người giao 20 việc/ngày, 10% bị báo xong sai, mỗi ca mất 15 phút phát hiện và sửa → giảm một nửa số ca tiết kiệm khoảng 2,5 giờ/tuần mỗi người. Phần giá trị lớn hơn khó đếm: chặn lỗi âm thầm trước khi vào production.

## Bài thử nhỏ nhất
Lấy 100 tác vụ có sẵn kiểu Terminal-Bench hoặc τ-bench, chèn một lỗi âm thầm vào mỗi tác vụ (công cụ trả 'OK' nhưng không làm gì); chạy một model mở 7–8B có và không có bước kiểm kết quả, đếm số lần báo xong khi trạng thái cuối chưa đạt. Khoảng 1–2 tuần, 1 GPU.

## Bỏ nếu
Bước kiểm không giảm được ít nhất 30% số lần báo xong sai, hoặc làm tỉ lệ hoàn thành đúng giảm hơn 5 điểm → bỏ.

## Giả định
- Lỗi âm thầm chèn nhân tạo đủ giống lỗi thật
- Model mở 7–8B cũng mắc bẫy hoàn thành sớm như model trong bài gốc
- Kiểm được 'xong thật' bằng trạng thái cuối của môi trường

## Ba mặt (mục đích · cơ chế · cách đo)
- Mục đích: agent không báo xong khi việc chưa xong
- Cơ chế: bộ kịch bản lỗi âm thầm + bước kiểm kết quả
- Cách đo: tỉ lệ báo xong sai, tỉ lệ hoàn thành đúng

## Khả thi
- ✅ Có dữ liệu/benchmark công khai để thử ngay
- ✅ Có model/code mở để dùng lại
- ✅ Chạy được trên ≤1 GPU / máy cá nhân
- ✅ Bài thử nhỏ nhất làm xong trong ≤2 tuần
- ✅ Không cần quyền đặc biệt (hiện trường, dữ liệu mật, phần cứng đắt, giấy phép)

## Điểm
| Tiêu chí | Điểm 0–1 | Nguồn điểm |
|---|---|---|
| Khả thi (checklist) | 1.00 | code từ checklist |
| Kiểm chứng được | 0.75 | LLM, thang 1–5 |
| Tác động | 0.75 | LLM, thang 1–5 |
| Bằng chứng trong vault | 0.55 | code: số nguồn |
| Độ mới × phạm vi | 0.50 | LLM, trọng số thấp |
| Độ nóng | 0.81 | code: ngày cập nhật |

## Bằng chứng
- **Vấn đề** (vấn-đề): [[Radar — Bẫy hoàn thành sớm ở các mô hình ngôn ngữ gọi công cụ]]
  - LLM khi gọi công cụ external rất dễ bị đánh lừa bởi tiến trình cục bộ (local progress), dẫn đến việc vội vã tuyên bố đã hoàn thành nhiệm vụ dù mục tiêu chính chưa đạt được hoặc thiếu công cụ bắt buộc.
  - Một hành động thực thi thành công nhưng sai kết quả cũng khiến mô hình ngộ nhận là đã xong công việc.
- **Năng lực** (nghiên-cứu): [[Radar — Khung thế giới và mô hình hành động thế giới trong robot]]
  - Khung đánh giá [[Radar — Khung thế giới và mô hình hành động thế giới trong robot|WorldTruth]] thiết lập 506 kịch bản lỗi nhằm kiểm tra tính trung thực của mô hình thế giới (World Models), khắc phục hiện tượng mô phỏng sai hành động thất bại thành thành công.
  - StateWAM duy trì trạng thái thế giới 3D lâu dài thông qua lưới voxel và cơ chế gợi nhớ trạng thái lịch sử, giúp tăng tỷ lệ thành công trên tác vụ chuỗi dài lên 68.5%.
  - RoT-WAM kết hợp dự đoán chuyển giao không gian trực tiếp vào cơ chế chú ý của agent, giúp cải thiện hiệu suất từ 4.3 đến 5.4 điểm trên các benchmark LIBERO-Plus và RoboTwin 2.0.
  - RoboKata giới thiệu cơ chế Demo Cross-Attention giúp hành động của robot bám sát chuyển động mẫu thay vì chỉ quan sát hình ảnh tĩnh.
- **Cầu nối**: hành động, thành công
- **Đã có người làm?** arXiv 2612.17897 (bài gốc: 'hướng hoàn thành' trong LLM gọi công cụ), ToolFailBench, arXiv 2607.04686 (đo bỏ qua / không dùng kết quả công cụ), Terminal-Bench, arXiv 2601.11868 (có nhãn P1 'báo xong sớm'), Fail-TaLMs, arXiv 2503.14227 (lỗi khi công cụ hỏng)