---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-03
status: draft
source_count: 6
---

# An ninh mạng và Kiểm thử Bảo mật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng và Kiểm thử Bảo mật]] · 6 nguồn · 🗓 2026-12-03

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tích hợp đầy đủ thông tin từ bản cũ và bản mới theo đúng các nguyên tắc yêu cầu:
- **[[Radar — An ninh mạng và Kiểm thử Bảo mật|ARES]]**: Nền tảng điều phối chiến dịch Red Team liên tục và xác thực bảo mật dành cho doanh nghiệp và các trung tâm vận hành an ninh (SOC). ARES giải quyết các hạn chế của phương pháp đánh giá bảo mật truyền thống bằng cách kết hợp giữa sự định hướng của con người và khả năng giải quyết tự động thông qua bộ giải quyết tấn công dạng đồ thị có hướng không chu trình (DAG). Hệ thống sở hữu cơ chế kiểm soát phạm vi ứng dụng nghiêm ngặt (ScopeGuard) để thực thi ranh giới kiểm thử, hồ sơ tiếng ồn OPSEC thích ứng và 66 module thực thi thực tế để mô phỏng các tác nhân đe dọa thực tế mà không gây gián đoạn hệ thống, đảm bảo an toàn vận hành cho hạ tầng sản xuất.
- **RedAmon**: Framework AI tự trị thể hiện bước tiến vượt bậc của AI trong bảo mật khi liên kết và tự động hóa toàn bộ chuỗi quy trình từ trinh sát, khai thác lỗi/lỗ hổng đến sau khai thác (hậu khai thác) thành một đường ống duy nhất, tự vận hành hoàn toàn mà không cần sự can thiệp của con người. RedAmon có khả năng phân loại các phát hiện, tự động đề xuất sửa đổi/bản vá mã nguồn và tự động mở Pull Request trên kho lưu trữ của người dùng để sửa lỗi. Trong đợt đánh giá hiệu năng, công cụ đã giải quyết thành công 101 trên tổng số 104 (đạt tỷ lệ 97.1%) thử thách thuộc benchmark bảo mật web XBOW dưới dạng hộp đen (black-box) hoàn toàn.
- **OpenCTI**: Nền tảng mã nguồn mở giúp các tổ chức quản lý tri thức, cấu trúc, lưu trữ, tổ chức và trực quan hóa dữ liệu về các mối đe dọa an ninh mạng (bao gồm cả thông tin kỹ thuật như TTPs, observables lẫn thông tin phi kỹ thuật). Cấu trúc dữ liệu của OpenCTI dựa trên tiêu chuẩn STIX2, cung cấp API GraphQL và giao diện người dùng trực quan, thân thiện. Hệ thống tích hợp sâu với các công cụ như MISP, TheHive và dễ dàng liên kết với các khung tiêu chuẩn như MITRE ATT&CK để liên kết thông tin kỹ thuật với nguồn gốc ban đầu. Sự kiện cộng đồng THREAD 2026 sẽ được tổ chức vào ngày 15/10 tại Paris.
- **OpenBao**: Giải pháp phần mềm mã nguồn mở được quản lý dưới các nguyên tắc quản trị mở của OpenSSF, dùng để quản lý, lưu trữ và phân phối dữ liệu nhạy cảm bao gồm bí mật (secrets), chứng chỉ (certificates) và khóa (keys). OpenBao mã hóa dữ liệu trước khi ghi vào bộ lưu trữ liên tục (như đĩa cục bộ hoặc PostgreSQL) và cung cấp nhật ký kiểm toán chi tiết.
- **wifit3**: Công cụ kiểm tra bảo mật Wi-Fi độc lập, mang đến giải pháp kiểm thử Wi-Fi USB gọn nhẹ viết bằng Python, chạy trên Linux, macOS và Windows mà không cần cài đặt các công cụ truyền thống hay phụ thuộc phức tạp như `aircrack-ng` hay `reaver`. wifit3 sử dụng thư viện Python thuần túy kết hợp PyUSB và Textual, hỗ trợ cả băng tần 2.4GHz và 5GHz, giao tiếp trực tiếp với các bộ chuyển đổi USB Wi-Fi được hỗ trợ để tránh xung đột driver nhân hệ điều hành. Các tính năng bao gồm quét thời gian thực, thu thập bắt tay WPA/WPA2, thu hoạch PMKID và tấn công hạ cấp EvilTwin WPA3.
- **GhostTrack**: Công cụ OSINT và thu thập thông tin hỗ trợ các chuyên gia bảo mật thu thập thông tin nhanh chóng từ số điện thoại hoặc địa chỉ IP mục tiêu, theo dõi vị trí IP, tra cứu thông tin từ số điện thoại mục tiêu và tìm kiếm tài khoản qua tên người dùng (username) trên mạng xã hội. Công cụ chạy trên Linux và Termux bằng Python 3, có thể kết hợp với công cụ Seeker để thu thập IP mục tiêu.
- **Tự động hóa Red Team bằng AI**: *RedAmon* là một khung kiểm thử an ninh mạng (red team) tự động hóa hoàn toàn từ giai đoạn trinh sát, khai thác đến sau khai thác mà không cần sự can thiệp của con người. Công cụ này đạt tỷ lệ giải quyết 97.1% (101/104) trên benchmark bảo mật web XBOW, tự động phân loại phát hiện, triển khai sửa lỗi mã nguồn và mở pull request trên kho lưu trữ.
- **Kiểm tra bảo mật không dây**: *wifit3* là công cụ kiểm tra bảo mật Wi-Fi độc lập qua cổng USB, chạy đồng nhất trên Linux, macOS và Windows. Nhờ xây dựng ngăn xếp không dây tích hợp (PyUSB & Textual), wifit3 tránh được xung đột trình điều khiển hạt nhân và không yêu cầu các công cụ phụ thuộc như aircrack-ng hay reaver. Công cụ hỗ trợ quét thời gian thực trên băng tần 2.4GHz & 5GHz, thu thập bắt tay WPA/WPA2, thu hoạch PMKID và tấn công hạ cấp EvilTwin WPA3.

## Nguồn (6)
- [[2026-10-02_radar_MafifriziARES|Mafifrizi/ARES]] · [link](https://github.com/Mafifrizi/ARES)
- [[2026-10-02_radar_HunxBytsGhostTrack|HunxByts/GhostTrack]] · [link](https://github.com/HunxByts/GhostTrack)
- [[2026-10-01_radar_OpenCTI-Platformopencti|OpenCTI-Platform/opencti]] · [link](https://github.com/OpenCTI-Platform/opencti)
- [[2026-09-30_radar_samugit83redamon|samugit83/redamon]] · [link](https://github.com/samugit83/redamon)
- [[2026-09-27_radar_derv82wifit3|derv82/wifit3]] · [link](https://github.com/derv82/wifit3)
- [[2026-09-27_radar_openbaoopenbao|openbao/openbao]] · [link](https://github.com/openbao/openbao)
