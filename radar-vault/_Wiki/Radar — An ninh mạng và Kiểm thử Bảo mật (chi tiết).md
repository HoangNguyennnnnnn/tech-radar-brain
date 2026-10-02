---
source_count: 6
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-10-02
---

# An ninh mạng và Kiểm thử Bảo mật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng và Kiểm thử Bảo mật]] · 6 nguồn · 🗓 2026-10-02

## Tổng hợp đầy đủ

- **[[Radar — An ninh mạng và Kiểm thử Bảo mật|ARES]]**: Nền tảng tự động hóa chiến dịch Red Team và xác thực bảo mật liên tục dành cho doanh nghiệp và các trung tâm vận hành an ninh (SOC). Hệ thống kết hợp cơ chế kiểm soát phạm vi ứng dụng ScopeGuard, hồ sơ tiếng ồn OPSEC thích ứng, bộ giải quyết tấn công đồ thị có hướng không chu trình (DAG) và 66 module thực thi thực tế để mô phỏng các tác nhân đe dọa thực tế mà không gây gián đoạn hệ thống.
- **RedAmon**: Framework AI tự trị liên kết các quy trình trinh sát, khai thác và sau khai thác thành một đường ống duy nhất. RedAmon có khả năng phân loại các phát hiện, đề xuất sửa đổi mã nguồn và tự động mở Pull Request trên kho lưu trữ của người dùng. Công cụ đã giải quyết thành công 101 trên tổng số 104 (97.1%) thử thách trong bài kiểm tra bảo mật web XBOW dưới dạng hộp đen hoàn toàn.
- **OpenCTI**: Nền tảng mã nguồn mở giúp các tổ chức quản lý tri thức và các chỉ dấu đe dọa an ninh mạng (observables). Cấu trúc dữ liệu của OpenCTI dựa trên tiêu chuẩn STIX2, cung cấp API GraphQL và giao diện người dùng trực quan. Hệ thống tích hợp sâu với các công cụ như MISP, TheHive và khung MITRE ATT&CK để liên kết thông tin kỹ thuật với nguồn gốc ban đầu.
- **OpenBao**: Giải pháp phần mềm mã nguồn mở được quản lý dưới các nguyên tắc quản trị mở của OpenSSF, dùng để quản lý, lưu trữ và phân phối dữ liệu nhạy cảm bao gồm bí mật (secrets), chứng chỉ (certificates) và khóa (keys). OpenBao mã hóa dữ liệu trước khi ghi vào bộ lưu trữ liên tục (như đĩa cục bộ hoặc PostgreSQL) và cung cấp nhật ký kiểm toán chi tiết.
- **wifit3**: Công cụ kiểm tra bảo mật Wi-Fi độc lập, chạy trên Linux, macOS và Windows mà không cần cài đặt các công cụ truyền thống như `aircrack-ng` hay `reaver`. wifit3 sử dụng thư viện Python thuần túy kết hợp PyUSB và Textual, giao tiếp trực tiếp với các bộ chuyển đổi USB Wi-Fi được hỗ trợ để tránh xung đột driver nhân hệ điều hành. Các tính năng bao gồm quét thời gian thực, thu thập bắt tay WPA/WPA2, thu hoạch PMKID và tấn công hạ cấp EvilTwin WPA3.
- **GhostTrack**: Công cụ OSINT và thu thập thông tin hỗ trợ theo dõi vị trí IP, tra cứu thông tin từ số điện thoại mục tiêu và tìm kiếm tài khoản qua tên người dùng (username) trên mạng xã hội. Công cụ chạy trên Linux và Termux bằng Python 3, có thể kết hợp với công cụ Seeker để thu thập IP mục tiêu.

## Nguồn (6)
- [[2026-10-02_radar_HunxBytsGhostTrack|HunxByts/GhostTrack]] · [link](https://github.com/HunxByts/GhostTrack)
- [[2026-10-02_radar_MafifriziARES|Mafifrizi/ARES]] · [link](https://github.com/Mafifrizi/ARES)
- [[2026-10-01_radar_OpenCTI-Platformopencti|OpenCTI-Platform/opencti]] · [link](https://github.com/OpenCTI-Platform/opencti)
- [[2026-09-30_radar_samugit83redamon|samugit83/redamon]] · [link](https://github.com/samugit83/redamon)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
- [[2026-09-27_radar_derv82wifit3|derv82/wifit3]] · [link](https://github.com/derv82/wifit3)