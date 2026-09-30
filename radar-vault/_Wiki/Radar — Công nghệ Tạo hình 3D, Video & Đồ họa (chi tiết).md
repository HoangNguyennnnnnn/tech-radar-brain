---
source_count: 6
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-07-31
---

# Công nghệ Tạo hình 3D, Video & Đồ họa — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Công nghệ Tạo hình 3D, Video & Đồ họa]] · 6 nguồn · 🗓 2026-07-31

## Tổng hợp đầy đủ

- **[[Radar — Công nghệ Tạo hình 3D, Video & Đồ họa|TRELLIS.2]] (Microsoft)**: Mô hình sinh 3D thế hệ mới với 4 tỷ tham số, chuyên dùng cho tác vụ chuyển đổi hình ảnh thành tài sản 3D chất lượng cao. Mô hình sử dụng cấu trúc voxel thưa "field-free" gọi là O-Voxel kết hợp với Sparse 3D VAE để nén tài sản vào không gian ẩn. TRELLIS.2 có thể xử lý các cấu trúc liên kết phức tạp (bề mặt mở như quần áo, lá cây, hình học phi đa tạp) và tạo ra đầy đủ các thuộc tính bề mặt PBR (Base Color, Roughness, Metallic, Opacity). Thời gian tạo hình trên GPU NVIDIA H100 dao động từ ~3 giây (độ phân giải 512³) đến ~60 giây (độ phân giải 1536³).
- **Flint (Microsoft)**: Ngôn ngữ trực quan hóa trung gian được thiết kế cho kỷ nguyên AI. Thay vì yêu cầu AI Agent hoặc lập trình viên phải tinh chỉnh các cấu hình biểu đồ phức tạp (trục, khoảng cách, nhãn), trình biên dịch Flint tự động tính toán các thiết lập tối ưu từ dữ liệu và loại biểu đồ. Flint hỗ trợ hơn 70 kiểu ngữ nghĩa dữ liệu và có thể biên dịch đầu ra thành các đặc tả Vega-Lite, ECharts, Chart.js, Plotly hoặc biểu đồ Excel gốc qua Office.js. Dự án cũng đi kèm một máy chủ MCP để tích hợp trực tiếp vào môi trường chat của agent.
- **Pascal Editor**: Trình biên dịch và chỉnh sửa kiến trúc 3D chạy trên nền tảng WebGPU và React Three Fiber. Dự án được cấu trúc dưới dạng Turborepo monorepo với 4 gói chính: `@pascal-app/core` (quản lý trạng thái cảnh qua Zustand, truy vấn không gian), `@pascal-app/viewer` (runtime kết xuất 3D), `@pascal-app/editor` (công cụ chỉnh sửa và UI tương tác trực tiếp) và `@pascal-app/nodes` (các định nghĩa nút dựng sẵn).
- **GeoLibre**: Nền tảng GIS cloud-native mã nguồn mở được xây dựng bằng Tauri v2, React, TypeScript, MapLibre GL JS, DuckDB-WASM Spatial và deck.gl. Ứng dụng chạy được trên trình duyệt web, desktop (Windows, macOS, Linux) và thiết bị di động (Android), giữ cho dữ liệu của người dùng hoàn toàn cục bộ và riêng tư. GeoLibre hỗ trợ hiển thị gạch 3D (3D Tiles) và các hiệu ứng trực quan hóa dữ liệu địa lý phức tạp.
- **Modly (Lightning Pixel)**: Ứng dụng desktop mã nguồn mở dành cho Windows, Linux và Apple Silicon macOS để tạo mô hình 3D từ ảnh chụp. Ứng dụng chạy hoàn toàn trên GPU cục bộ của người dùng thông qua backend Python (sử dụng môi trường ảo venv) và frontend TypeScript/Electron, hỗ trợ làm mịn và giảm lưới (decimate) các mô hình được nhập vào trực tiếp trong ứng dụng.
- **Remotion**: Bộ công cụ lập trình video bằng React dành cho kỷ nguyên AI Agent. Remotion cho phép tạo video thông qua mã nguồn React, chỉnh sửa trực quan bằng thao tác kéo thả, kết nối với dữ liệu động và tự động hóa quy trình kết xuất hàng loạt (batch rendering) hàng triệu video trên hạ tầng máy chủ tự vận hành (như AWS Lambda, Vercel).

---

## Nguồn (6)
- [[2026-07-31_radar_microsoftflint-chart|microsoft/flint-chart]] · [link](https://github.com/microsoft/flint-chart)
- [[2026-07-31_radar_remotion-devremotion|remotion-dev/remotion]] · [link](https://github.com/remotion-dev/remotion)
- [[2026-07-31_radar_microsoftTRELLIS2|microsoft/TRELLIS.2]] · [link](https://github.com/microsoft/TRELLIS.2)
- [[2026-07-29_radar_pascalorgeditor|pascalorg/editor]] · [link](https://github.com/pascalorg/editor)
- [[2026-07-29_radar_opengeosGeoLibre|opengeos/GeoLibre]] · [link](https://github.com/opengeos/GeoLibre)
- [[2026-07-29_radar_lightningpixelmodly|lightningpixel/modly]] · [link](https://github.com/lightningpixel/modly)