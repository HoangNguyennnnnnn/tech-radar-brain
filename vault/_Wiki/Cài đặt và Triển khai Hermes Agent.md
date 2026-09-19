---
source_count: 1
sources:
- '[[2026-06-21_httpsrawgithubusercontentcomnousresearch|2026-06-21 httpsrawgithubusercontentcomnousresearch]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Hướng dẫn chi tiết quy trình cài đặt, cấu hình môi trường Python 3.11 và thiết lập kho lưu trữ Git cho Hermes Agent trên Windows và Linux."
aliases: ["Hermes Agent installation"]
---

# Cài đặt và Triển khai Hermes Agent

Hướng dẫn chi tiết quy trình cài đặt trên Windows, Linux, cấu hình kho lưu trữ Git và thiết lập môi trường phát triển Python cho [[Hermes Agent]].

## Tùy chọn Cài đặt và Môi trường Phân phối

[[Hermes Agent]] cung cấp quy trình thiết lập linh hoạt tùy thuộc vào hệ điều hành của người dùng. Đối với hệ điều hành Windows, trình cài đặt tự động tải xuống gói MinGit di động có dung lượng khoảng 45MB trong trường hợp hệ thống chưa cài đặt sẵn Git. 

Đối với việc cài đặt thủ công thông qua mã nguồn, trình cài đặt tiêu chuẩn sẽ tạo ra một bản checkout Git đầy đủ tại biến môi trường `$HERMES_HOME/hermes-agent`, thường nằm ở đường dẫn `~/.hermes/hermes-agent`. 

## Yêu cầu Kỹ thuật và Kiểm thử Mã nguồn

Khi thực hiện nhân bản (clone) thủ công kho lưu trữ của [[Hermes Agent]], hệ thống yêu cầu môi trường Python phiên bản chính xác là **3.11**. Sau khi thiết lập môi trường, người dùng tiến hành cài đặt toàn bộ các phụ thuộc cần thiết cùng công cụ phát triển bằng câu lệnh của công cụ `uv`:

\[ \text{uv pip install -e ".[all,dev]"} \]

Để xác minh quá trình cài đặt thành công cũng như đảm bảo tính toàn vẹn của mã nguồn hệ thống, nhà phát triển sử dụng tập lệnh kiểm thử tự động được cung cấp sẵn tại đường dẫn `scripts/run_tests.sh`. Toàn bộ các nguồn tài nguyên và kỹ năng mở rộng của nền tảng cũng có thể được tìm thấy tại Skills Hub chính thức đặt tại trang web `agentskills.io`.

## Liên quan
- [[Hermes 3 (LLM)]]
- [[AI Hermes (Nous Research)]]
- [[Hermes Agent Commands]]
- [[OpenClaw Migration]]