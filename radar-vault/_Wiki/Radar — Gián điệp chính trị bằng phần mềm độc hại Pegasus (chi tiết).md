---
source_count: 9
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/vấn-đề
- radar-detail
type: note
updated: 2026-07-07
---

# Gián điệp chính trị bằng phần mềm độc hại Pegasus — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Gián điệp chính trị bằng phần mềm độc hại Pegasus]] · 9 nguồn · 🗓 2026-07-07

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật thông tin công nghệ đã được tích hợp đầy đủ, giữ nguyên toàn bộ chi tiết từ bản cũ và bổ sung các thông tin mới một cách gọn gàng, hệ thống:

### 1. Vụ tấn công phần mềm gián điệp Pegasus nhắm vào Nghị viện Châu Âu
*   **Bối cảnh**: Stelios Kouloglou là một nhà báo điều tra nổi tiếng người Hy Lạp, được bầu làm Nghị sĩ Nghị viện Châu Âu (MEP) vào năm 2015 (hoạt động trong giai đoạn 2014-2023) và hiện là cựu Nghị sĩ. Ông từng là thành viên dự khuyết của ủy ban PEGA — ủy ban đặc biệt được thành lập để điều tra việc các chính phủ châu Âu lạm dụng phần mềm gián điệp điện thoại. Đây là lần đầu tiên một thành viên của ủy ban điều tra PEGA được xác nhận là nạn nhân công khai của phần mềm gián điệp.
*   **Diễn biến vụ việc**: Citizen Lab, đơn vị bảo vệ quyền kỹ thuật số tại Đại học Toronto, đã tiến hành phân tích và xác nhận điện thoại iPhone của ông Kouloglou bị nhiễm phần mềm gián điệp Pegasus (do tập đoàn NSO Group phát triển) nhiều lần. Thiết bị bị xâm nhập vào tháng 10/2022 và tiếp tục bị tấn công vào tháng 3/2023. Thời điểm bị tấn công trùng khớp với các giai đoạn hoạt động then chốt của ủy ban PEGA, cho phép kẻ tấn công thu thập và có thể đã đánh cắp các thông tin mật, không công khai của ủy ban điều tra, vi phạm nghiêm trọng quyền bảo mật, quyền miễn trừ và đặc quyền của Nghị viện EU.
*   **Phát hiện kỹ thuật & Quy trách nhiệm**: Citizen Lab hiện chưa quy kết trách nhiệm cho một quốc gia hay chính phủ cụ thể nào và không tìm thấy bằng chứng/dấu hiệu cho thấy chính phủ Hy Lạp đứng sau vụ việc. Tuy nhiên, phân tích kỹ thuật phát hiện sự trùng lặp giữa đợt lây nhiễm đầu tiên (tháng 10/2022) với một chiến dịch Pegasus từng nhắm vào các nhà báo và nhà hoạt động lưu vong nói tiếng Nga và Belarus ở châu Âu. Điều này gợi ý thủ phạm là một khách hàng của NSO Group có thẩm quyền giám sát tại nhiều quốc gia châu Âu.
*   **Phản ứng từ các bên**: 
    *   Ông Kouloglou gọi vụ tấn công/hành vi xâm nhập này là "liều lĩnh". 
    *   Các nhà lập pháp châu Âu lên án mạnh mẽ, mô tả vụ việc là mối đe dọa trực tiếp đến nền dân chủ và là "cuộc tấn công trực tiếp vào pháp quyền". Họ yêu cầu và kêu gọi Ủy ban Châu Âu phải có hành động pháp lý cụ thể, áp đặt các giới hạn nghiêm ngặt để kiểm soát việc sử dụng phần mềm gián điệp trên toàn bộ khối 27 quốc gia thành viên.
    *   Các nhóm bảo vệ quyền tự do dân sự, bao gồm Tổ chức Ân xá Quốc tế (Amnesty International), lên tiếng chỉ trích EU chậm trễ trong việc triển khai các biện pháp ngăn chặn phần mềm gián điệp.

### 2. Các tin tức an ninh mạng và công nghệ mới cập nhật
*   **Lỗ hổng thiếu MFA tại ngân hàng**: Ghi nhận trường hợp thực tế một nạn nhân 84 tuổi bị đánh cắp 30.000 USD từ tài khoản ngân hàng do tổ chức tài chính không bắt buộc sử dụng MFA/2FA. Tin tặc thậm chí đã xâm nhập tài khoản Gmail của nạn nhân để thiết lập bộ lọc thư rác nhằm ẩn mọi cảnh báo giao dịch từ ngân hàng.
*   **Điện toán bảo mật bị lung lay**: Nhà nghiên cứu Muhammad Usama Sardar (TU Dresden) sử dụng công cụ ProVerif chứng minh giao thức "attested TLS" – cơ chế chứng thực từ xa (remote attestation) dùng trong Intel TDX, AMD và hạ tầng Google Cloud – tồn tại lỗi kiến trúc cơ bản, đe dọa trực tiếp đến chủ quyền dữ liệu của Châu Âu.
*   **Triệt phá mạng botnet NetNut**: Google Cloud, FBI, Lumen và Shadowserver đã phối hợp làm suy yếu nghiêm trọng mạng proxy dân cư NetNut. Mạng này kiểm soát ít nhất 2 triệu thiết bị (chủ yếu là phần cứng phát trực tuyến TV nhỏ) thông qua việc phân phối bộ công cụ SDK dưới danh nghĩa kiếm tiền từ băng thông nhàn rỗi.
*   **[[Radar — An ninh mạng- Sự cố Rò rỉ, Mã độc & Tội phạm Công nghệ|Sự cố rò rỉ]] dữ liệu tại AdaptHealth**: Công ty thiết bị y tế AdaptHealth báo cáo lên SEC về việc bị tấn công qua phương thức social engineering nhắm vào một nhà thầu phụ bên thứ ba. Tin tặc đã truy cập vào môi trường đám mây của công ty từ ngày 15/6, lấy đi dữ liệu cá nhân (PII), thông tin sức khỏe (PHI) và tệp mật khẩu thanh toán bảo hiểm của bệnh nhân.
*   **Rò rỉ dữ liệu trên Claude Code**: Lỗi #74066 trên GitHub của `claude-code` (phiên bản 2.1.199 trên macOS) ghi nhận hiện tượng rò rỉ bộ nhớ đệm/phiên làm việc. Một tài khoản Enterprise ZDR bất ngờ nhận được phản hồi từ AI liên quan đến việc xây dựng đền thờ trong game Minecraft – một tác vụ thuộc về tài khoản khác, dấy lên lo ngại về tính bảo mật của dữ liệu nhạy cảm.
*   **Phương thức tấn công NightVision**: Nghiên cứu giới thiệu phương thức tấn công hộp đen NightVision, cho phép ước tính các thông số kiến trúc của LLM (chiều ẩn, độ sâu, số lượng tham số) chỉ bằng cách truy cập API hạn chế (đo lường thời gian phản hồi ký tự đầu tiên TTFT và phân tích phổ xác suất log của các token đầu ra).

## Nguồn (9)
- [[2026-07-07_radar_EU_urged_to_act_after_Pegasus_|EU urged to act after Pegasus infects phone of spyware inquiry MEP]] · [link](https://www.theregister.com/security/2026/07/06/eus-latest-spyware-scandal-prompts-calls-for-urgent-action/5267054) · 📅 Mon, 06 Jul 2026 19:00:00 +0200
- [[2026-07-04_radar_Espionage_Against_the_European|Espionage Against the European Parliament]] · [link](https://citizenlab.ca/research/member-of-committee-investigating-spyware-hacked-with-pegasus/) · 📅 Fri, 03 Jul 2026 20:38:26 +0000
- [[2026-07-06_radar_MFA-optional_banks_leave_safe_|MFA-optional banks leave safe doors (and accounts) wide open for thieves to pillage]] · [link](https://www.theregister.com/security/2026/07/05/mfa-optional-banks-leave-safe-doors-and-accounts-wide-open-for-thieves-to-pillage/5266161) · 📅 Sun, 05 Jul 2026 17:01:00 +0200
- [[2026-07-05_radar_Potential_sessioncache_leakage|Potential session/cache leakage between workspace instances or consumer accounts]] · [link](https://github.com/anthropics/claude-code/issues/74066) · 📅 Sat, 04 Jul 2026 14:03:40 +0000
- [[2026-07-05_radar_Confidential_computings_core_t|Confidential computing's core trust mechanism is broken. The fix may not exist]] · [link](https://www.theregister.com/security/2026/07/04/confidential-computings-core-trust-mechanism-is-broken-the-fix-may-not-exist/5266056) · 📅 Sat, 04 Jul 2026 12:03:00 +0200
- [[2026-07-05_radar_AdaptHealth_says_attackers_swe|AdaptHealth says attackers sweet-talked their way into cloud systems and stole patient data]] · [link](https://www.theregister.com/security/2026/07/03/adapthealth-crooks-stole-our-passwords-patient-health-data/5266512) · 📅 Fri, 03 Jul 2026 16:29:00 +0200
- [[2026-07-05_radar_NetNut_cracked_as_Google_and_F|NetNut cracked as Google and FBI target 2 million-device botnet]] · [link](https://www.theregister.com/security/2026/07/03/netnut-cracked-as-google-and-fbi-target-2-million-device-botnet/5266414) · 📅 Fri, 03 Jul 2026 14:03:00 +0200
- [[2026-07-04_radar_Politician_who_investigated_sp|Politician who investigated spyware abuses had his phone hacked with Pegasus spyware]] · [link](https://techcrunch.com/2026/07/02/politician-who-investigated-spyware-abuses-had-his-phone-hacked-with-pegasus-spyware/) · 📅 Fri, 03 Jul 2026 05:05:00 +0000
- [[2026-07-04_radar_Black-Box_Inference_of_LLM_Arc|Black-Box Inference of LLM Architectural Properties with Restrictive API Access]] · [link](https://arxiv.org/abs/2607.01313) · 📅 Fri, 03 Jul 2026 00:00:00 -0400