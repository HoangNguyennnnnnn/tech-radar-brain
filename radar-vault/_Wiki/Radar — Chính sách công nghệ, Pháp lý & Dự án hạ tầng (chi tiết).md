---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-07-04
status: draft
source_count: 8
---

# Chính sách công nghệ, Pháp lý & Dự án hạ tầng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Chính sách công nghệ, Pháp lý & Dự án hạ tầng]] · 8 nguồn · 🗓 2026-07-04

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật note tổng hợp tin công nghệ, tích hợp đầy đủ thông tin cũ và mới theo đúng các yêu cầu của bạn:

- **NVIDIA MCG Toolkit**: Nhằm giúp các nhà phát triển tuân thủ các quy định pháp lý ngày càng nghiêm ngặt như Đạo luật AB-2013 của California và Đạo luật AI của EU (EU AI Act), NVIDIA cung cấp bộ công cụ MCG Toolkit. Công cụ này tự động hóa quy trình tạo các "model cards" - tài liệu mô tả chi tiết cách thức hoạt động, mục đích sử dụng, giấy phép, dữ liệu huấn luyện và hiệu năng của mô hình AI trước khi phát hành.
- **CMA điều tra phí App Store**: Cơ quan Quản lý Cạnh tranh và Thị trường Vương quốc Anh (CMA) đang tham vấn về các yêu cầu mới liên quan đến hành vi "điều hướng" (steering) trên nền tảng di động của Apple và Google. CMA muốn các hãng này cho phép nhà phát triển ứng dụng tự do hướng dẫn khách hàng thanh toán qua các kênh bên ngoài để tránh mức phí hoa hồng cao của kho ứng dụng. Google cho biết họ đã thực hiện các thay đổi tương ứng dự kiến có hiệu lực từ ngày 30/6, trong khi Apple chưa đưa ra bình luận.
- **Tái cấu trúc dự án đường sắt HS2**: Báo cáo từ Văn phòng Kiểm toán Quốc gia Anh (NAO) cho biết Bộ Giao thông Vận tải Anh đã đồng ý đơn giản hóa các thông số kỹ thuật của dự án đường sắt cao tốc HS2. Dự án sẽ loại bỏ công nghệ vận hành tàu tự động (ATO) ở Giai đoạn 1 và giảm tốc độ vận hành tối đa từ 360 km/h xuống 320 km/h. Thay đổi này ước tính giúp tiết kiệm từ 1 tỷ đến 2,5 tỷ bảng Anh và đẩy nhanh thời gian mở cửa ít nhất một năm, dù sẽ làm giảm 1,3 tỷ bảng Anh lợi ích dài hạn do thời gian di chuyển chậm hơn.
- **Lỗi hệ thống quản lý nhập cư Atlas**: Báo cáo từ Thanh tra trưởng Độc lập về Biên giới và Nhập cư Anh chỉ ra rằng hệ thống quản lý hồ sơ mới Atlas của Bộ Nội vụ Anh (thay thế hệ thống CID cũ từ năm 2000 sau 8 năm phát triển) đang gặp lỗi nghiêm trọng. Hệ thống không thể cung cấp dữ liệu phản hồi về kết quả các vụ kháng cáo tị nạn cho các nhân viên xử lý hồ sơ, cản trở khả năng học hỏi và theo dõi xu hướng xử lý nhập cư.
- **Vật liệu truyền dẫn của Arcturus**: Startup Arcturus do Amir Mashal sáng lập công bố công nghệ sử dụng tia laser để truyền vật liệu nano carbon vào đồng và nhôm. Vật liệu mới này giúp giảm một nửa tổn thất năng lượng do tỏa nhiệt trên lưới điện, giúp tăng ngay lập tức khoảng 3% sản lượng điện truyền tải trung bình và lên tới 10% trong thời gian cao điểm mà không cần tăng kích thước đường dây.
- **Dự án phần cứng tự chế của Valve**: Mặc dù Valve quyết định không tự sản xuất màn hình e-ink cho Steam Machine, họ đã mở nguồn toàn bộ dự án dưới tên gọi "Inkterface". Trên GitLab, Valve cung cấp danh sách linh kiện chi tiết (bao gồm Adafruit ESP32 Feather, bảng e-ink Adafruit 5.83", nam châm, ốc vít) cùng video hướng dẫn lắp ráp chi tiết để người dùng tự thực hiện hoặc các bên thứ ba (như JSAUX) có thể sản xuất thương mại.
- **Trình soạn thảo Wordgard**: Được thiết kế không phải như một trình chỉnh sửa HTML tự do thông thường, mà là một hệ thống soạn thảo văn bản phong phú có cấu trúc (schema-based). Wordgard cho phép kiểm soát chính xác loại nội dung được hỗ trợ, cung cấp API mạnh mẽ, hỗ trợ viết từ phải sang trái (RTL), khả năng cộng tác thời gian thực của nhiều người dùng và khả năng tiếp cận tốt cho người dùng khuyết tật.
- **Tối ưu hóa phần cứng NPU với Hawk**: Việc viết nhân hiệu năng cao cho NPU là một nút thắt cổ chai lớn trong ngành do các ràng buộc phần cứng và phân cấp bộ nhớ phức tạp. Khung **Hawk** giải quyết vấn đề này bằng cách tích hợp các tri thức phần cứng vào LLM thông qua ba mô-đun: Tổng hợp tri thức thời gian chạy (liên kết ngữ cảnh lỗi với ngữ nghĩa thực thi), Truy xuất tri thức nhận biết nút thắt cổ chai (truy xuất 2D trong không gian cú pháp và ngữ nghĩa phần cứng), và Chưng cất tri thức dựa trên phản hồi thực thi thực tế. Thử nghiệm trên các khối lượng công việc NPU thực tế cho thấy Hawk cải thiện đáng kể độ chính xác và hiệu năng của nhân được tạo ra.

## Nguồn (8)
- [[2026-07-04_radar_Valve_open-source_the_Steam_Ma|Valve open-source the Steam Machine e-ink screen so you can make your own]] · [link](https://www.gamingonlinux.com/2026/07/valve-open-source-the-steam-machine-e-ink-screen-so-you-can-make-your-own/) · 📅 Fri, 03 Jul 2026 13:01:49 +0000
- [[2026-07-04_radar_Wordgard_In-browser_rich-text_|Wordgard: In-browser rich-text editor from the creator of ProseMirror]] · [link](https://wordgard.net/) · 📅 Fri, 03 Jul 2026 08:50:47 +0000
- [[2026-07-04_radar_Hawk_Harnessing_Hardware-Aware|Hawk: Harnessing Hardware-Aware Knowledge for High-Performance NPU Kernel Generation]] · [link](https://arxiv.org/abs/2607.01590) · 📅 Fri, 03 Jul 2026 00:00:00 -0400
- [[2026-07-01_radar_How_to_Automate_AI_Model_Docum|How to Automate AI Model Documentation with the NVIDIA MCG Toolkit]] · [link](https://developer.nvidia.com/blog/how-to-automate-ai-model-documentation-with-the-nvidia-mcg-toolkit/feed/) · 📅 2026-06-30T22:41:36Z
- [[2026-07-01_radar_Arcturus_could_halve_the_grids|Arcturus could halve the grid’s electrical losses using its nano-infused metals]] · [link](https://techcrunch.com/2026/06/30/arcturus-could-halve-the-grids-electrical-losses-using-its-nano-infused-copper/) · 📅 Tue, 30 Jun 2026 15:01:42 +0000
- [[2026-07-01_radar_UK_regulator_wants_Apple_and_G|UK regulator wants Apple and Google to let devs steer clear of app store fees]] · [link](https://www.theregister.com/applications/2026/06/30/uk-regulator-wants-apple-and-google-to-let-devs-steer-clear-of-app-store-fees/5264370) · 📅 Tue, 30 Jun 2026 15:52:09 +0200
- [[2026-07-01_radar_HS2s_latest_reset_ditches_auto|HS2's latest reset ditches autonomous train tech to get project back on track]] · [link](https://www.theregister.com/offbeat/2026/06/30/hs2s-latest-reset-ditches-autonomous-train-tech-to-get-project-back-on-track/5264000) · 📅 Tue, 30 Jun 2026 11:15:00 +0200
- [[2026-07-01_radar_Atlas_shrugs_New_UK_asylum_see|Atlas shrugs: New UK asylum seeker IT system failed to help case workers learn from appeals]] · [link](https://www.theregister.com/public-sector/2026/06/30/atlas-shrugs-new-uk-asylum-seeker-it-system-failed-to-help-case-workers-learn-from-appeals/5263557) · 📅 Tue, 30 Jun 2026 10:30:00 +0200
