---
source_count: 9
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-09-30'
---

# Công cụ lập trình, tiện ích hệ thống và tài nguyên phát triển — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công cụ lập trình, tiện ích hệ thống và tài nguyên phát triển]] · 9 nguồn · 🗓 2026-09-29

## Tổng hợp đầy đủ

- **Công cụ hệ thống và kết nối**:
  - **Submarine** tích hợp terminal, SFTP, chuyển tiếp cổng (SOCKS, HTTP, local, remote), nhân bản thư mục và đồng bộ hóa hồ sơ mã hóa đầu cuối (sử dụng Argon2id + AES-256-GCM) vào một cửa sổ duy nhất. Ứng dụng hỗ trợ chia đôi màn hình phiên làm việc và tính năng phát sóng đầu vào (broadcast input) để gửi lệnh đến nhiều máy chủ cùng lúc.
  - **Rift** là trình quản lý cửa sổ xếp gạch (tiling window manager) hiệu năng cao dành cho macOS. Rift hỗ trợ nhiều kiểu bố cục (Tiling, BSP, Floating, Master-stack, Scrolling columns) và hoạt động mượt mà khi bật tính năng "Displays have separate Spaces" mà không yêu cầu tắt SIP (System Integrity Protection).
- **Trình biên dịch và hạ tầng dạng mã nguồn**:
  - **scriptc** của Vercel Labs sử dụng trình biên dịch TypeScript để phân tích cú pháp và kiểm tra kiểu dữ liệu, sau đó biên dịch trực tiếp sang IR có kiểu dữ liệu, mã C, LLVM IR, mã máy bản địa hoặc WebAssembly (WASI Preview 1). Các bản dựng tĩnh của scriptc tích hợp một runtime bản địa siêu nhỏ và không chứa Node.js hay công cụ JavaScript nào.
  - **Alchemy** định nghĩa hạ tầng đám mây và logic ứng dụng dưới dạng một chương trình Effect duy nhất bằng TypeScript. Công cụ này loại bỏ hoàn toàn các tệp cấu hình YAML hay runtime thứ hai, tự động thiết lập các liên kết IAM, biến môi trường và SDK chỉ với một dòng lệnh (ví dụ: liên kết một Worker với một R2 bucket).
  - **fearless_simd** là một thư viện Rust giúp lập trình SIMD (Single Instruction, Multiple Data) một cách an toàn và dễ dàng hơn thông qua các hàm nội tại (intrinsics) và các trừu tượng hóa an toàn, giảm thiểu tối đa việc sử dụng mã `unsafe`.
- **Tiện ích dòng lệnh và tài nguyên học tập**:
  - **Dust** (du-dust) là phiên bản viết bằng Rust của lệnh `du`, cung cấp biểu đồ trực quan dạng thanh ngay trên terminal để người dùng dễ dàng nhận biết thư mục nào đang chiếm dụng nhiều dung lượng đĩa nhất.
  - **navi** là công cụ tra cứu phím tắt và lệnh tương tác cho dòng lệnh, sử dụng `fzf` hoặc `skim` bên dưới để gợi ý động các tham số cho lệnh, giúp người dùng không cần phải nhớ các câu lệnh CLI phức tạp.
  - **Mimik** là tiện ích mở rộng trình duyệt hoạt động hoàn toàn cục bộ, tự động ghi lại mọi thao tác nhấp chuột, nhập liệu, phím tắt và chuyển trang để tạo thành một tài liệu hướng dẫn trực quan kèm ảnh chụp màn hình được chú thích, hỗ trợ xuất ra nhiều định dạng.
  - Dự án **free-programming-books** của Free Ebook Foundation tiếp tục duy trì danh sách các tài liệu và sách lập trình miễn phí bằng nhiều ngôn ngữ trên GitHub, trở thành một trong những kho lưu trữ phổ biến nhất trên nền tảng này.

---

## Nguồn (9)
- [[2026-09-29_radar_SinaXhpmSubmarine|SinaXhpm/Submarine]] · [link](https://github.com/SinaXhpm/Submarine)
- [[2026-09-29_radar_denisidoronavi|denisidoro/navi]] · [link](https://github.com/denisidoro/navi)
- [[2026-09-29_radar_EbookFoundationfree-programmin|EbookFoundation/free-programming-books]] · [link](https://github.com/EbookFoundation/free-programming-books)
- [[2026-09-28_radar_linebenderfearless_simd|linebender/fearless_simd]] · [link](https://github.com/linebender/fearless_simd)
- [[2026-09-28_radar_vercel-labsscriptc|vercel-labs/scriptc]] · [link](https://github.com/vercel-labs/scriptc)
- [[2026-09-27_radar_bootandydust|bootandy/dust]] · [link](https://github.com/bootandy/dust)
- [[2026-09-26_radar_alchemy-runalchemy|alchemy-run/alchemy]] · [link](https://github.com/alchemy-run/alchemy)
- [[2026-09-25_radar_westpoint-iomimik|westpoint-io/mimik]] · [link](https://github.com/westpoint-io/mimik)
- [[2026-09-25_radar_acsandmannrift|acsandmann/rift]] · [link](https://github.com/acsandmann/rift)

## Liên quan
- [[Radar — Tiện ích dòng lệnh (CLI) và Quản lý hệ thống tối giản]]