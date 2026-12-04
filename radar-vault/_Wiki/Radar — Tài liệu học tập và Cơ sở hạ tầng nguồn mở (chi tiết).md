---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: 2026-12-03
---

# Tài liệu học tập và Cơ sở hạ tầng nguồn mở — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Tài liệu học tập và Cơ sở hạ tầng nguồn mở]] · 9 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Các tài nguyên giáo dục mã nguồn mở và cơ sở hạ tầng phần mềm đang đóng vai trò quan trọng trong việc phổ biến kiến thức công nghệ. Dự án free-programming-books (được quản lý bởi Free Ebook Foundation) tiếp tục duy trì danh sách các tài liệu học lập trình miễn phí được phân loại theo ngôn ngữ và chủ đề, trở thành một trong những kho lưu trữ lớn nhất trên GitHub. Đồng hành cùng cộng đồng học thuật, CCF-Deadlines cung cấp các công cụ (Website, Python CLI, WeChat Applet) giúp các nhà nghiên cứu theo dõi chính xác thời hạn nộp bài của các hội nghị khoa học máy tính được xếp hạng bởi CCF và các tổ chức quốc tế.
Về mặt tài liệu kỹ thuật hệ thống, Đại học Illinois Urbana-Champaign đã mở rộng và chuẩn hóa cuốn sách giáo khoa mã nguồn mở "Coursebook" dành cho môn học Lập trình hệ thống (CS 341), sử dụng ngôn ngữ C làm chuẩn mực. Đối với những người muốn làm chủ hạ tầng đám mây, tài liệu hướng dẫn nổi tiếng "Kubernetes The Hard Way" của Kelsey Hightower cung cấp quy trình thiết lập thủ công một cụm Kubernetes (v1.32.x) từ đầu mà không sử dụng các tập lệnh tự động, giúp người học hiểu rõ cách thức hoạt động và kết nối của các thành phần cốt lõi như etcd, containerd và TLS certificates.
Trong lĩnh vực hạ tầng blockchain và học máy, Paradigm phát triển reth (Rust [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung|Ethereum]]) – một client lớp thực thi (execution layer) của [[Radar — Công nghệ Blockchain và Cầu nối phi tập trung|Ethereum]] tập trung vào tính mô-đun và hiệu năng vượt trội, tương thích với tất cả các triển khai lớp đồng thuận (Consensus Layer) hỗ trợ Engine API. TensorFlow tiếp tục duy trì vị thế là nền tảng học máy mã nguồn mở toàn diện với các API ổn định cho Python và C++. GitHub cũng cập nhật kho lưu trữ runner-images chứa mã nguồn cấu hình các máy ảo (VM images) sử dụng cho GitHub-hosted runners và Azure Pipelines, hỗ trợ các hệ điều hành mới nhất như Ubuntu 26.04 và macOS 26. Cuối cùng, cuốn sách "人生进阶指南" (Lifelong Learning Guide) của tác giả Han Xiankai chia sẻ phương pháp học tập chủ động, cách thức cộng tác hiệu quả với AI và thực hiện các dự án thực tế trong kỷ nguyên số.
- **[[Radar — Tài liệu học tập và Cơ sở hạ tầng nguồn mở|free-programming-books]]**: Dự án được quản lý bởi Free Ebook Foundation (một tổ chức phi lợi nhuận của Mỹ), cung cấp danh mục sách lập trình, khóa học, tài liệu tương tác và podcast miễn phí được phân loại theo ngôn ngữ lập trình và chủ đề. Đây là một trong những kho lưu trữ có lượng đóng góp cộng đồng lớn nhất trên GitHub.
- **人生进阶指南 (up)**: Cuốn sách hướng dẫn học tập trọn đời trong thời đại AI của tác giả Han Xiankai (chủ tịch Công ty Điện toán Đám mây Token Trung Quốc). Tài liệu nhấn mạnh quy trình: phát hiện vấn đề -> chủ động học tập -> cộng tác với AI -> hoàn thành nhiệm vụ thực tế -> lưu lại bằng chứng -> đánh giá và chuyển giao kinh nghiệm. Sách cung cấp các phương pháp học tiếng Anh thực tế, phát triển dự án và phục hồi cá nhân dưới dạng tệp EPUB và PDF miễn phí.
- **CCF-Deadlines**: Công cụ hỗ trợ các nhà nghiên cứu theo dõi thời hạn nộp bài của các hội nghị khoa học máy tính toàn cầu và các hội nghị được xếp hạng bởi Hiệp hội Máy tính Trung Quốc (CCF). Dự án cung cấp cổng thông tin web, ứng dụng WeChat, tiện ích Raycast, plugin SwiftBar, đăng ký iCal và tiện ích mở rộng Chrome.
- **Kubernetes The Hard Way**: Tài liệu hướng dẫn thực hành nổi tiếng của Kelsey Hightower, giúp người học tự tay thiết lập một cụm Kubernetes cơ bản (gồm 1 nút điều khiển và 2 nút làm việc trên kiến trúc ARM64 hoặc AMD64) mà không sử dụng bất kỳ tập lệnh tự động nào, nhằm mục đích hiểu rõ cách thức hoạt động và kết nối của các thành phần như etcd, containerd, cni.
- **UIUC Coursebook**: Giáo trình lập trình hệ thống nhập môn mã nguồn mở được sử dụng trong khóa học CS 341 tại Đại học Illinois Urbana-Champaign. Giáo trình chuẩn hóa và mở rộng từ dự án wikibook ban đầu của Angrave, tập trung hoàn toàn vào ngôn ngữ C và nhân Linux, hỗ trợ xuất bản dưới dạng PDF, Markdown và HTML.
- **GitHub Actions Runner Images**: Kho lưu trữ chứa mã nguồn được sử dụng để tạo các hình ảnh máy ảo (VM images) cho các máy chạy do GitHub lưu trữ (Actions) cũng như các tác nhân do Microsoft lưu trữ (Azure Pipelines). Các cấu hình hình ảnh mới nhất bao gồm Ubuntu 26.04 (x64/Arm64), macOS 26 (Intel/Arm64), Xcode 27 và Windows Server 2025.
- **hey**: Công cụ tạo tải HTTP nhỏ gọn viết bằng Go, được thiết kế để thay thế cho ApacheBench (ab). hey hỗ trợ các điểm cuối HTTP2, cho phép cấu hình số lượng yêu cầu, mức độ đồng thời, giới hạn tốc độ (QPS) và thời gian chạy, sau đó xuất kết quả thống kê chi tiết hoặc định dạng CSV.

## Nguồn (9)
- [[2026-10-01_radar_ccfddlccf-deadlines|ccfddl/ccf-deadlines]] · [link](https://github.com/ccfddl/ccf-deadlines)
- [[2026-09-30_radar_byoungdup|byoungd/up]] · [link](https://github.com/byoungd/up)
- [[2026-09-30_radar_cs341-illinoiscoursebook|cs341-illinois/coursebook]] · [link](https://github.com/cs341-illinois/coursebook)
- [[2026-09-29_radar_EbookFoundationfree-programmin|EbookFoundation/free-programming-books]] · [link](https://github.com/EbookFoundation/free-programming-books)
- [[2026-09-28_radar_tensorflowtensorflow|tensorflow/tensorflow]] · [link](https://github.com/tensorflow/tensorflow)
- [[2026-09-28_radar_paradigmxyzreth|paradigmxyz/reth]] · [link](https://github.com/paradigmxyz/reth)
- [[2026-09-28_radar_actionsrunner-images|actions/runner-images]] · [link](https://github.com/actions/runner-images)
- [[2026-09-27_radar_kelseyhightowerkubernetes-the-|kelseyhightower/kubernetes-the-hard-way]] · [link](https://github.com/kelseyhightower/kubernetes-the-hard-way)
- [[2026-10-01_radar_rakyllhey|rakyll/hey]] · [link](https://github.com/rakyll/hey)