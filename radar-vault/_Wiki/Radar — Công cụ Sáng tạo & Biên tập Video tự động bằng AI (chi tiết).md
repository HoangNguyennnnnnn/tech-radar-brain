---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-26
---

# Công cụ Sáng tạo & Biên tập Video tự động bằng AI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI]] · 5 nguồn · 🗓 2026-09-26

## Tổng hợp đầy đủ

Dưới đây là bản note tổng hợp tin công nghệ đã được cập nhật và tích hợp đầy đủ thông tin:

-   **[[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Diffusion Studio]]**: Trình biên tập video cho phép các Agent (Claude Code, Codex, Gemini CLI hoặc Pi) điều khiển trực tiếp. Các tác vụ như cắt ghép, xóa từ thừa, thêm phụ đề, hiệu chỉnh màu sắc, tạo đồ họa chuyển động và chèn tài nguyên tạo từ AI đều được ghi trực tiếp thành code, giúp Agent luôn nắm bắt được trạng thái mới nhất của video. Công cụ này được thiết kế chuyên biệt cho Agent, nơi mọi thao tác chỉnh sửa được chuyển đổi linh hoạt giữa mã nguồn và giao diện, cho phép Agent tự động áp dụng hiệu ứng.
-   **[[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|OpenCreator]]**: (Trước đây là KrillinAI) Không gian làm việc mã nguồn mở tích hợp sử dụng Codex CLI làm công cụ thực thi cốt lõi kết hợp với runtime cục bộ ổn định và giao diện trực quan. Công cụ cung cấp các mẫu tạo kịch bản (bao gồm kịch bản video ngắn), dịch thuật video, lồng tiếng, tạo hoạt ảnh stick-figure, viết bài đăng mạng xã hội, tạo hình ảnh và chỉnh sửa video toàn diện.
-   **[[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|AutoClip]]**: Hệ thống cắt ghép video tự động, sử dụng kiến trúc FastAPI + Celery + [[Radar — Sự cố rò rỉ dữ liệu sao lưu tại Redis|Redis]] + SQLite để xử lý hàng đợi tác vụ tải và cắt video. Hệ thống tích hợp mô hình ngôn ngữ lớn [[Radar — Công cụ Sáng tạo & Biên tập Video tự động bằng AI|Qwen]] (Thông Di Thiên Vấn) để hiểu nội dung video từ các nền tảng như YouTube/Bilibili. AI phân tích phụ đề và hình ảnh để nhận diện các khoảnh khắc "high-light", tự động cắt và tạo các bộ sưu tập video nổi bật. Người dùng có thể quản lý, sắp xếp danh sách phát thông qua giao diện React kéo thả.
-   **Open Video Downloader**: Đơn giản hóa việc sử dụng công cụ dòng lệnh `yt-dlp` bằng một giao diện đồ họa hiện đại. Công cụ này hỗ trợ tải video, toàn bộ danh sách phát, trích xuất âm thanh, tải phụ đề/metadata từ hàng trăm trang web. Nó tích hợp quản lý hàng đợi thông minh, tự động cập nhật `yt-dlp` và hỗ trợ xác thực bằng cookie trình duyệt.
-   **chinese-novelist-skill**: Công cụ viết tiểu thuyết tự động phiên bản v2.0. Nó áp dụng quy trình hỏi đáp 3 lớp để định hình cốt truyện, ghi nhớ phong cách hành văn của người dùng qua các phiên làm việc, hỗ trợ viết song song qua các sub-agent và tự động kiểm tra tính nhất quán của nội dung (tự động viết lại tối đa 3 lần nếu không đạt yêu cầu). Công cụ cho phép Agent tự động lập kế hoạch, viết và hiệu chỉnh các bộ tiểu thuyết tiếng Trung dài từ 10 đến 50 chương với cơ chế tự động sửa lỗi nếu không đạt yêu cầu về độ dài hoặc tính nhất quán.

## Nguồn (5)
- [[2026-09-22_radar_krillinaiOpenCreator|krillinai/OpenCreator]] · [link](https://github.com/krillinai/OpenCreator)
- [[2026-09-22_radar_zhouxiaokaautoclip|zhouxiaoka/autoclip]] · [link](https://github.com/zhouxiaoka/autoclip)
- [[2026-09-22_radar_diffusionstudioeditor|diffusionstudio/editor]] · [link](https://github.com/diffusionstudio/editor)
- [[2026-09-21_radar_PenglongHuangchinese-novelist-|PenglongHuang/chinese-novelist-skill]] · [link](https://github.com/PenglongHuang/chinese-novelist-skill)
- [[2026-09-22_radar_jely2002youtube-dl-gui|jely2002/youtube-dl-gui]] · [link](https://github.com/jely2002/youtube-dl-gui)