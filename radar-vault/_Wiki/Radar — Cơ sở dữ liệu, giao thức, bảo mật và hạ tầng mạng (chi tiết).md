---
source_count: 11
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-09-29
---

# Cơ sở dữ liệu, giao thức, bảo mật và hạ tầng mạng — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Cơ sở dữ liệu, giao thức, bảo mật và hạ tầng mạng]] · 11 nguồn · 🗓 2026-09-29

## Tổng hợp đầy đủ

- **Cơ sở dữ liệu và ORM thế hệ mới**:
  - **HydraDB** phân tách hoàn toàn phần lưu trữ và tính toán. Dữ liệu đồ thị, nhật ký ghi trước (WAL) và các chỉ mục duyệt được lưu trữ bền vững trên S3, trong khi các nút tính toán (graph-node) và nút lập chỉ mục (graph-indexer) chỉ lưu trạng thái tạm thời trên bộ nhớ hoặc SSD cục bộ, cho phép mở rộng quy mô linh hoạt mà không cần di chuyển dữ liệu đồ thị.
  - **Toasty** là một ORM bất đồng bộ (async ORM) mới dành cho Rust, hỗ trợ cả cơ sở dữ liệu SQL (SQLite, PostgreSQL, MySQL) và NoSQL (DynamoDB). Toasty không che giấu các khả năng của cơ sở dữ liệu đích mà tối ưu hóa các truy vấn dựa trên đặc thù của từng hệ quản trị cơ sở dữ liệu.
  - **codebase-memory-mcp** là máy chủ MCP hỗ trợ lập chỉ mục toàn bộ kho mã nguồn trung bình trong vài mili giây (và nhân Linux với 28 triệu dòng code trong 3 phút). Công cụ sử dụng phân tích cây cú pháp tree-sitter trên 162 ngôn ngữ kết hợp với Hybrid LSP để tạo ra đồ thị tri thức về hàm, lớp và chuỗi gọi lệnh, giúp giảm 99% lượng token tiêu thụ khi tác nhân AI truy vấn cấu trúc mã nguồn.
- **Bảo mật và quản lý hạ tầng**:
  - **OpenBao** là dự án mã nguồn mở được quản lý dưới nguyên tắc quản trị mở của OpenSSF, đóng vai trò là giải pháp thay thế cho các công cụ quản lý bí mật thương mại. OpenBao mã hóa dữ liệu nhạy cảm trước khi ghi xuống bộ lưu trữ vật lý (hỗ trợ PostgreSQL, disk, v.v.) và cung cấp nhật ký kiểm toán chi tiết.
  - **Mobile Verification Toolkit (MVT)** là bộ công cụ pháp y kỹ thuật số do Amnesty International Security Lab phát triển nhằm đơn giản hóa việc thu thập và phân tích các dấu vết pháp y để phát hiện thiết bị Android và iOS có khả năng bị xâm nhập bởi các chiến dịch phần mềm gián điệp (như Pegasus). Phiên bản v3 mới nhất giới thiệu một số thay đổi lớn trong định dạng đầu ra.
  - **wifit3** là công cụ kiểm thử bảo mật Wi-Fi độc lập, đa nền tảng (Linux, Windows, macOS) chỉ sử dụng kết nối USB. wifit3 tự xây dựng ngăn xếp không dây riêng bằng Python (với PyUSB và Textual) để tránh phụ thuộc vào trình điều khiển nhân hệ điều hành hoặc các công cụ truyền thống như aircrack-ng.
  - **Nginx Proxy Manager** cung cấp giao diện quản trị trực quan dựa trên Docker để quản lý các máy chủ proxy ngược Nginx, hỗ trợ cấp chứng chỉ SSL miễn phí qua Let's Encrypt và thiết lập danh sách kiểm soát truy cập (Access Lists).
- **Hạ tầng mạng và hệ điều hành**:
  - **Reth** (Rust Ethereum) là client lớp thực thi Ethereum tập trung vào tính mô-đun, hiệu suất và sự thân thiện với nhà phát triển. Dự án do Paradigm dẫn dắt và tương thích với tất cả các triển khai lớp đồng thuận (Consensus Layer) hỗ trợ Engine API.
  - **[[Radar — Ứng dụng tự lưu trữ (Self-hosted) & Hệ điều hành máy chủ gia đình|umbrelOS 2.0]]** (dự kiến phát hành bản ổn định vào ngày 22/09/2026) là hệ điều hành máy chủ gia đình trực quan, cho phép người dùng tự lưu trữ hơn 300 ứng dụng từ Umbrel App Store trên các phần cứng Intel/AMD, Raspberry Pi 5 hoặc máy ảo để giữ toàn quyền kiểm soát dữ liệu cá nhân.
  - **Kubernetes The Hard Way** của Kelsey Hightower là tài liệu hướng dẫn từng bước thiết lập thủ công một cụm Kubernetes (sử dụng k8s v1.32.x, containerd v2.1.x, etcd v3.6.x) trên các máy ảo ARM64 hoặc AMD64 nhằm mục đích giáo dục và hiểu sâu về kiến trúc hệ thống.
  - Thư viện **tokenizers** của [[Hugging Face]] đang tiến tới phiên bản v1.0.0.rc.0, tối ưu hóa hiệu suất xử lý ngôn ngữ tự nhiên trên mọi phần cứng và chuẩn bị đưa lại toàn bộ API Python tương thích với thư viện `transformers`.

---

## Nguồn (11)
- [[2026-09-28_radar_tokio-rstoasty|tokio-rs/toasty]] · [link](https://github.com/tokio-rs/toasty)
- [[2026-09-28_radar_getumbrelumbrel|getumbrel/umbrel]] · [link](https://github.com/getumbrel/umbrel)
- [[2026-09-28_radar_paradigmxyzreth|paradigmxyz/reth]] · [link](https://github.com/paradigmxyz/reth)
- [[2026-09-27_radar_derv82wifit3|derv82/wifit3]] · [link](https://github.com/derv82/wifit3)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
- [[2026-09-27_radar_kelseyhightowerkubernetes-the-|kelseyhightower/kubernetes-the-hard-way]] · [link](https://github.com/kelseyhightower/kubernetes-the-hard-way)
- [[2026-09-27_radar_NginxProxyManagernginx-proxy-m|NginxProxyManager/nginx-proxy-manager]] · [link](https://github.com/NginxProxyManager/nginx-proxy-manager)
- [[2026-09-25_radar_DeusDatacodebase-memory-mcp|DeusData/codebase-memory-mcp]] · [link](https://github.com/DeusData/codebase-memory-mcp)
- [[2026-09-24_radar_hydra-dbhydradb|hydra-db/hydradb]] · [link](https://github.com/hydra-db/hydradb)
- [[2026-09-24_radar_huggingfacetokenizers|huggingface/tokenizers]] · [link](https://github.com/huggingface/tokenizers)
- [[2026-09-24_radar_mvt-projectmvt|mvt-project/mvt]] · [link](https://github.com/mvt-project/mvt)