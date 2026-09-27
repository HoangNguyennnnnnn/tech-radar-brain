---
source_count: 5
status: archived
tags:
- type/radar
- domain/tech
- radar-kind/xu-hướng
- radar-detail
type: note
updated: '2026-07-28'
---

# Hạ tầng đám mây, Trung tâm dữ liệu và Thách thức về năng lượng, bảo mật — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Hạ tầng đám mây, Trung tâm dữ liệu và Thách thức về năng lượng, bảo mật]] · 5 nguồn · 🗓 2026-07-05

## Tổng hợp đầy đủ

- **Lỗ hổng của Điện toán bảo mật:** Nhà nghiên cứu Muhammad Usama Sardar (TU Dresden) đã sử dụng công cụ ProVerif để xác minh giao thức "attested TLS" - cơ chế cốt lõi của Điện toán bảo mật được Intel (TDX), AMD và Google Cloud quảng bá. Kết quả cho thấy giao thức này có lỗi kiến trúc cơ bản khiến nó không thể chứng minh được tính tin cậy tuyệt đối của chip. Ngoài ra, các công cụ quản lý chạy dưới hệ điều hành trên chip Intel và AMD nằm ngoài phạm vi đánh giá của các khung chủ quyền châu Âu như SecNumCloud.
- **Vận động hành lang môi trường tại EU:** Ủy ban Châu Âu đã sửa đổi dự thảo quy định xếp hạng môi trường (từ A đến G) cho các trung tâm dữ liệu. Thay vì bắt buộc đầu tư vào các dự án năng lượng sạch trong cùng khu vực như dự thảo tháng 3, quy định mới cho phép các trung tâm dữ liệu mua chứng chỉ năng lượng tái tạo từ bất kỳ quốc gia thành viên EU nào khác để giảm chi phí vận hành.
- **Giải pháp LTAP của Databricks:** Nhằm giải quyết thách thức hợp nhất OLTP (đọc ghi dòng nhỏ, thường xuyên) và OLAP (đọc ghi cột lớn, theo lô) phục vụ cho các tác vụ của tác tử AI, Databricks giới thiệu LTAP. Giải pháp này hoạt động dựa trên công cụ tính toán mới Reyden và Lakebase (PostgreSQL không máy chủ trên lưu trữ đối tượng mở), giúp hợp nhất dữ liệu trực tiếp tại lớp lưu trữ của data lakehouse mà không cần sao chép dữ liệu (zero copies).
- **Sự cố rò rỉ dữ liệu tại AdaptHealth:** AdaptHealth báo cáo lên SEC về một vụ [[Radar — Các vụ tấn công mạng gây thiệt hại lớn tại Mỹ, Romania và rò rỉ dữ liệu Paidwork|tấn công mạng]] xảy ra vào ngày 15/6/2026. Kẻ tấn công đã sử dụng kỹ thuật xã hội nhắm vào một nhà thầu phụ bên thứ ba để xâm nhập vào môi trường đám mây của AdaptHealth, đánh cắp dữ liệu bệnh nhân nhạy cảm (PII, thông tin sức khỏe) và một tệp mật khẩu liên quan đến thanh toán bảo hiểm. Số an sinh xã hội và chi tiết thanh toán không bị ảnh hưởng.
- **Lò phản ứng hạt nhân in 3D của Ampera:** Startup Ampera ra mắt nguyên mẫu lò phản ứng hạt nhân vi mô đầu tiên có lõi và bình áp suất bằng silicon carbide in 3D hoàn toàn. Lò phản ứng hoạt động dưới dạng lò phản ứng thorium cận tới hạn (subcritical), thể rắn (solid-state), sử dụng hạt nhiên liệu TRISO chứa thorium-232, hướng tới việc cung cấp năng lượng sạch, mass-produced cho các trung tâm dữ liệu và ứng dụng quốc phòng.

---

## Nguồn (5)
- [[2026-07-05_radar_Confidential_computings_core_t|Confidential computing's core trust mechanism is broken. The fix may not exist]] · [link](https://www.theregister.com/security/2026/07/04/confidential-computings-core-trust-mechanism-is-broken-the-fix-may-not-exist/5266056) · 📅 Sat, 04 Jul 2026 12:03:00 +0200
- [[2026-07-05_radar_AdaptHealth_says_attackers_swe|AdaptHealth says attackers sweet-talked their way into cloud systems and stole patient data]] · [link](https://www.theregister.com/security/2026/07/03/adapthealth-crooks-stole-our-passwords-patient-health-data/5266512) · 📅 Fri, 03 Jul 2026 16:29:00 +0200
- [[2026-07-05_radar_Startup_targets_datacenters_wi|Startup targets datacenters with 3D-printed nuclear reactor module]] · [link](https://www.theregister.com/systems/2026/07/03/startup-targets-datacenters-with-3d-printed-nuclear-reactor-module/5266480) · 📅 Fri, 03 Jul 2026 15:36:00 +0200
- [[2026-07-05_radar_EU_appears_to_find_datacenter_|EU appears to find datacenter emissions easier to offset than lobbyists]] · [link](https://www.theregister.com/on-prem/2026/07/03/eu-appears-to-find-datacenter-emissions-easier-to-offset-than-lobbyists/5265814) · 📅 Fri, 03 Jul 2026 11:15:00 +0200
- [[2026-07-05_radar_Databricks_unifies_OLTP_and_OL|Databricks unifies OLTP and OLAP, depending on what counts as a copy]] · [link](https://www.theregister.com/databases/2026/07/03/databricks-unifies-oltp-and-olap-depending-on-what-counts-as-a-copy/5265733) · 📅 Fri, 03 Jul 2026 10:30:00 +0200

## Liên quan
- [[Radar — Mạng phi tập trung, Bảo mật và Vượt tường lửa]]