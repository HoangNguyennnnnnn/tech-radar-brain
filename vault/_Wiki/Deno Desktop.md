---
source_count: 1
sources:
- '[[2026-06-23_Desktop_apps_Deno_Docs|2026-06-23 Desktop apps Deno Docs]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Deno Desktop

Deno Desktop là một công cụ và tính năng tích hợp trong hệ sinh thái Deno (chính thức xuất hiện từ phiên bản v2.9.0), cho phép biến bất kỳ dự án Deno nào — từ một tệp TypeScript đơn lẻ cho đến các ứng dụng web phức tạp — thành một ứng dụng desktop độc lập (self-contained desktop application).

== Kiến trúc và Đặc điểm nổi bật ==
* **Small by default, full Node compatibility**: Sử dụng WebView mặc định của hệ điều hành để tối ưu kích thước binary, đồng thời tận dụng toàn bộ hệ sinh thái `npm` thông qua lớp tương thích Node của Deno. Người phát triển cũng có thể tùy chọn backend Chromium (CEF) được đóng gói sẵn khi cần đảm bảo tính nhất quán về hiển thị trên macOS, Windows và Linux.
* **Framework auto-detection**: Tự động nhận diện các framework phổ biến như Next.js, Astro, Fresh, Remix, Nuxt, SvelteKit, SolidStart, TanStack Start, hoặc các dự án Vite SSR mà không yêu cầu thay đổi mã nguồn.
* **In-process bindings**: Giao tiếp giữa backend và UI thông qua các kênh trong tiến trình (in-process channels) thay vì IPC dựa trên socket truyền thống, giúp loại bỏ độ trễ vòng lặp giữa mã Deno và webview.
* **Cross-compilation**: Cho phép biên dịch chéo cho nhiều nền tảng (macOS, Windows, Linux) từ một máy tính duy nhất.
* **Built-in binary-diff auto-update**: Tích hợp sẵn cơ chế cập nhật tự động sử dụng tệp manifest `latest.json` và các bản vá `bsdiff`, hỗ trợ tự động khôi phục (rollback) khi khởi động thất bại.

== Các thành phần cốt lõi ==
* **HTTP Serving**: Tích hợp chặt chẽ với `Deno.serve()`, tự động liên kết với địa chỉ mà webview trỏ tới mà không cần chỉ định thủ công cổng hay hostname.
* **Windows & Bindings**: Quản lý vòng đời cửa sổ qua `Deno.BrowserWindow`, hỗ trợ gọi trực tiếp mã Deno từ webview thông qua `bindings.<name>()`.
* **Giao diện hệ thống**: Cung cấp các API chuẩn cho menu ứng dụng, menu ngữ cảnh, system tray, macOS dock, các hộp thoại gốc (`prompt()`, `alert()`, `confirm()`), và thông báo hệ điều hành (Web Notification API).
* **Developer Experience**: Hỗ trợ `--hmr` cho việc thay thế module nóng (Hot Module Replacement), công cụ DevTools hợp nhất cho cả runtime và webview, cùng hệ thống báo cáo lỗi toàn diện.