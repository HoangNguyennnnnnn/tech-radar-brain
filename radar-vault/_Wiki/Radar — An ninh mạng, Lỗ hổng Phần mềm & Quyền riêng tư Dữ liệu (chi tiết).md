---
source_count: 17
status: draft
tags:
- type/radar
- domain/tech
- radar-kind/thông-tin
- radar-detail
type: note
updated: '2026-07-09'
---

# An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — An ninh mạng, Lỗ hổng Phần mềm & Quyền riêng tư Dữ liệu]] · 17 nguồn · 🗓 2026-07-08

## Tổng hợp đầy đủ

Dưới đây là bản cập nhật tổng hợp tin công nghệ, tích hợp toàn bộ thông tin cũ và mới theo đúng các nguyên tắc yêu cầu:

*   **Lỗ hổng nghiêm trọng của Cisco**: Lỗi CVE-2026-20230 trong Unified Communications Manager cho phép kẻ tấn công giành quyền root thông qua các yêu cầu HTTP không được xác thực đúng cách. Trong khi đó, lỗi zero-day CVE-2026-20245 trên thiết bị Cisco Catalyst SD-WAN đã bị khai thác từ trước để nâng cấp tài khoản admin lên quyền root tại một nhà cung cấp dịch vụ viễn thông.
*   **Microsoft dùng AI chống tội phạm mạng**: Đơn vị Tội phạm Kỹ thuật số của Microsoft đã áp dụng phân tích AI kết hợp với Đạo luật RICO của Mỹ để triệt hạ hơn 200 tên miền và máy chủ điều khiển (C2) của hai dòng mã độc StealC và Amadey. Chiến dịch có sự tham gia của Europol và nhiều hãng bảo mật lớn, khôi phục khoảng 27 triệu thông tin đăng nhập bị đánh cắp.
*   **Rò rỉ dữ liệu y tế từ AI (Bài 25)**: Các nhà nghiên cứu Đức phát hiện ra rằng các mô hình AI phân loại (discriminative AI) dùng trong chẩn đoán hình ảnh, điện tâm đồ (ECG) và bệnh án điện tử có thể bị tấn công MIA với tỷ lệ thành công "gần như hoàn hảo" đối với từng cá nhân, đặc biệt là những nhóm bệnh nhân ít xuất hiện trong dữ liệu huấn luyện.
*   **Sự cố rò rỉ dữ liệu tại KDDI**: KDDI phát hiện truy cập trái phép vào hệ thống dịch vụ email do họ quản lý cho bản thân và các ISP địa phương khác vào ngày 17/6. Dù mật khẩu đã được băm và mã hóa, có tới 14,2 triệu địa chỉ email và mật khẩu (bao gồm cả các tài khoản đã ngừng hoạt động) có nguy cơ bị rò rỉ.
*   **Tập dữ liệu PHANTOM (Bài 53)**: Nhằm hạ thấp rào cản nghiên cứu bảo mật cho VLM, PHANTOM cung cấp 47.524 mẫu tấn công đối nghịch được tạo sẵn bao phủ 10 danh mục nguy hại chính và 55 danh mục phụ, giúp các nhà nghiên cứu đánh giá độ an toàn và thiết lập các hàng rào phòng thủ hiệu quả hơn.
*   **Bối cảnh sa thải trong ngành công nghệ**: Ngành công nghệ đang chứng kiến một nghịch lý khi nhiều công ty báo cáo doanh thu kỷ lục nhưng vẫn tiếp tục cắt giảm nhân sự. Theo Layoffs.fyi, khoảng 120.000 vai trò công nghệ đã bị loại bỏ trong năm 2026. Tháng 5 ghi nhận số lượng sa thải cao nhất trong nhiều năm qua, và AI là nguyên nhân được trích dẫn nhiều nhất.
*   **Đợt cắt giảm nhân sự và tái cấu trúc tại Microsoft**: 
    *   Microsoft đã loại bỏ khoảng 4.800 vị trí (tương đương 2,1% lực lượng lao động toàn cầu), ảnh hưởng nặng nề nhất đến mảng kinh doanh thương mại và bộ phận Xbox. Lãnh đạo nhân sự Microsoft, bà Amy Coleman, khẳng định các vị trí bị cắt giảm "không bị thay thế bởi AI", nhưng thừa nhận "AI đang thay đổi cách thức hoàn thành công việc" thông qua tự động hóa các tác vụ hàng ngày.
    *   Dưới sự điều hành của tân CEO Asha Sharma, Microsoft đã thực hiện đợt tái cấu trúc lớn nhất trong lịch sử bộ phận Xbox. Đợt cắt giảm này sẽ loại bỏ khoảng 3.200 vị trí trong suốt năm tài chính 2027 (bao gồm 1.600 người bị sa thải ngay lập tức tại bộ phận Xbox) và chuyển giao 4 studio sang quản lý mới, đồng thời thoái vốn khỏi một số studio game. Đáng chú ý, hầu hết các nhà phát triển làm việc trên bộ công cụ game huyền thoại idTech tại id Software đều đã bị sa thải, đánh dấu sự kết thúc của một kỷ nguyên công nghệ game quan trọng.
*   **Tình hình cắt giảm tại các ông lớn công nghệ khác**: 
    *   Oracle đã âm thầm cắt giảm 21.000 nhân viên (khoảng 13% nhân sự) trong vòng 12 tháng qua.
    *   Meta, Amazon, Google và Coinbase cũng cắt giảm nhân sự dù vẫn duy trì mức lương cao cho các vị trí cốt lõi.
    *   Block thừa nhận trực tiếp rằng họ cắt giảm nhân sự để dồn ngân sách đầu tư vào AI.
*   **Thị trường tuyển dụng kỹ sư phần mềm (SWE)**: Báo cáo từ Levels.fyi cho thấy các kỹ sư phần mềm có kinh nghiệm vẫn giữ được vị thế tốt tại các công ty đang tăng trưởng nhanh. Điển hình là Anthropic và OpenAI, nơi các lời mời tuyển dụng kỹ sư phần mềm cấp cao (Senior SWE) đạt mức lương hàng năm lần lượt khoảng 810.000 USD và 605.000 USD.
*   **Chương trình Startup Battlefield Australia**: Thông báo gia hạn chót nộp hồ sơ đến ngày 20/7/2026. Tám startup xuất sắc nhất sẽ được thuyết trình trực tiếp tại sự kiện Stripe Tour Sydney vào ngày 19/8/2026 để giành các phần thưởng tín dụng phí Stripe trị giá lên tới 15.000 USD, cùng tấm vé vàng tiến thẳng vào danh sách Startup Battlefield 200 tại sự kiện TechCrunch Disrupt ở San Francisco vào tháng 10.
*   **Các công cụ phát triển phần mềm và công nghệ mới**:
    *   **Davit**: Một giao diện người dùng (UI) bản xứ dành cho các container của Apple, được xây dựng hoàn toàn bằng SwiftUI. Davit giao tiếp trực tiếp với daemon container nguồn mở của Apple qua XPC, hỗ trợ quản lý container, mở terminal nhanh, chỉnh sửa cấu hình TOML và tự động cài đặt nền tảng mà không cần quyền quản trị viên.
    *   **Kokoro**: Mô hình chuyển văn bản thành giọng nói (TTS) cục bộ chỉ có 82 triệu tham số nhưng có khả năng tạo ra giọng nói tự nhiên chất lượng cao bằng tiếng Anh, tiếng Trung và tiếng Ấn Độ trực tiếp trên CPU. Người dùng có thể dễ dàng thiết lập qua container Kokoro-FastAPI (dung lượng khoảng 5GB).
    *   **Kirki**: Công cụ xây dựng trang trực quan đầu tiên cho WordPress sử dụng giao diện canvas vô cực tự do, tích hợp sẵn hệ thống quản trị nội dung (CMS) giúp tạo ra các website tải nhanh hơn và không bị phình mã nguồn so với các page builder truyền thống.
    *   **Jim's TrueType QR Code Font**: Một dự án nguồn mở tạo ra font chữ OpenType thực nghiệm, tự động chuyển đổi các đoạn văn bản nằm trong dấu ngoặc vuông thành mã QR Code hiển thị được trên màn hình.
    *   **30papers.com**: Trang web tổng hợp 30 bài báo khoa học cốt lõi về học máy do Ilya Sutskever lựa chọn, được trình bày dưới định dạng thân thiện cho người mới bắt đầu.
    *   **NVIDIA Isaac GR00T**: Bộ công cụ hỗ trợ các nhà phát triển xây dựng quy trình làm việc lặp đi lặp lại để phát triển các kỹ năng chuyên biệt cho robot nhân hình (humanoid robots).

## Nguồn (17)
- [[2026-07-08_radar_Final_extension_Startup_Battle|Final extension: Startup Battlefield Australia applications now close July 20]] · [link](https://techcrunch.com/2026/07/07/final-extension-startup-battlefield-australia-applications-now-close-july-20/) · 📅 Tue, 07 Jul 2026 22:30:00 +0000
- [[2026-07-08_radar_Show_HN_Davit_a_Apple_Containe|Show HN: Davit, a Apple Containers UI]] · [link](https://davit.app) · 📅 Tue, 07 Jul 2026 18:44:29 +0000
- [[2026-07-08_radar_Local_CPU-Friendly_High-Qualit|Local, CPU-Friendly, High-Quality TTS (Text-to-Speech) with Kokoro]] · [link](https://ariya.io/2026/03/local-cpu-friendly-high-quality-tts-text-to-speech-with-kokoro/) · 📅 Tue, 07 Jul 2026 18:24:10 +0000
- [[2026-07-08_radar_Develop_Humanoid_Robot_Policie|Develop Humanoid Robot Policies End-to-End with NVIDIA Isaac GR00T]] · [link](https://developer.nvidia.com/blog/develop-humanoid-robot-policies-end-to-end-with-nvidia-isaac-gr00t/feed/) · 📅 2026-07-07T17:33:40Z
- [[2026-07-08_radar_Jims_TrueType_QR_Code_Font|Jim's TrueType QR Code Font]] · [link](https://github.com/jimparis/qr-font) · 📅 Tue, 07 Jul 2026 16:30:42 +0000
- [[2026-07-08_radar_30paperscom_Ilyas_30_essential|30papers.com – Ilya's 30 essential ML papers, in a beginner friendly format]] · [link](https://30papers.com/) · 📅 Tue, 07 Jul 2026 15:58:13 +0000
- [[2026-07-08_radar_Microsoft_fire_idTech_team_at_|Microsoft fire idTech team at Id software]] · [link](https://gamefromscratch.com/microsoft-fire-idtech-team-at-id-software/) · 📅 Tue, 07 Jul 2026 15:33:20 +0000
- [[2026-07-08_radar_Meet_Kirki_WordPresss_First_Vi|Meet Kirki: WordPress’s First Visual Builder With An Infinite Canvas]] · [link](https://smashingmagazine.com/2026/07/kirki-wordpress-visual-builder-infinite-canvas/) · 📅 Tue, 07 Jul 2026 10:00:00 GMT
- [[2026-07-07_radar_Software_engineers_can_still_r|Software engineers can still rake in big bucks by working for fast-growing companies]] · [link](https://www.theregister.com/ai-and-ml/2026/07/06/software-engineers-can-still-rake-in-big-bucks-by-working-for-fast-growing-companies/5267213) · 📅 Mon, 06 Jul 2026 21:57:45 +0200
- [[2026-07-07_radar_Every_major_tech_layoff_in_202|Every major tech layoff in 2026 that has name-checked AI]] · [link](https://techcrunch.com/2026/07/06/the-running-list-major-tech-layoffs-in-2026-where-employers-cited-ai/) · 📅 Mon, 06 Jul 2026 18:35:00 +0000
- [[2026-07-07_radar_Microsoft_says_the_world_is_ch|Microsoft says the world is changing faster than it can keep up as it guts commercial, Xbox teams]] · [link](https://www.theregister.com/software/2026/07/06/microsoft-says-the-world-is-changing-faster-than-it-can-keep-up-as-it-guts-commercial-xbox-teams/5267032) · 📅 Mon, 06 Jul 2026 17:58:24 +0200
- [[2026-07-07_radar_Microsoft_lays_off_nearly_5000|Microsoft lays off nearly 5,000 employees across Xbox, commercial sales]] · [link](https://techcrunch.com/2026/07/06/microsoft-lays-off-nearly-5000-employees-across-xbox-commercial-sales/) · 📅 Mon, 06 Jul 2026 15:32:43 +0000
- [[2026-06-25_radar_The_hits_keep_on_coming_for_Ci|The hits keep on coming for Cisco vulnerabilities]] · [link](https://www.theregister.com/security/2026/06/24/the-hits-keep-on-coming-for-cisco-vulnerabilities/5261797) · 📅 Thu, 25 Jun 2026 00:27:53 +0200
- [[2026-06-25_radar_Microsoft_uses_AI_to_link_two_|Microsoft uses AI to link two malware operations in racketeering suit]] · [link](https://www.theregister.com/security/2026/06/24/microsoft-uses-ai-to-link-two-malware-operations-in-racketeering-suit/5261656) · 📅 Wed, 24 Jun 2026 19:42:22 +0200
- [[2026-06-25_radar_Medical_diagnosis_AIs_can_be_t|Medical diagnosis AIs can be tricked into telling whose data trained them]] · [link](https://www.theregister.com/ai-and-ml/2026/06/24/medical-diagnosis-ais-can-be-tricked-into-telling-whose-data-trained-them/5261501) · 📅 Wed, 24 Jun 2026 17:01:00 +0200
- [[2026-06-24_radar_You_have_got_to_be_KDDI-ng_Jap|You have got to be KDDI-ng – Japanese telco exposes 14.2 million managed email credentials]] · [link](https://www.theregister.com/cyber-crime/2026/06/24/you-have-got-to-be-kddi-ng-japanese-telco-exposes-142-million-managed-email-credentials/5260555) · 📅 Wed, 24 Jun 2026 06:56:48 +0200
- [[2026-06-24_radar_PHANTOM_A_Large-Scale_Dataset_|PHANTOM: A Large-Scale Dataset of Multimodal Adversarial Attacks for Vision-Language Models]] · [link](https://arxiv.org/abs/2606.24388) · 📅 Wed, 24 Jun 2026 00:00:00 -0400

## Liên quan
- [[Radar — An ninh mạng, Bảo mật thông tin và Quyền riêng tư người dùng]]