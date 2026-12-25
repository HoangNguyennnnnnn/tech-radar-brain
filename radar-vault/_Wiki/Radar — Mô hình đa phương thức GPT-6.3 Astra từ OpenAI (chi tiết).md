---
type: note
tags: [type/radar, domain/tech, radar-kind/thông-tin, radar-detail]
updated: 2026-12-25
status: draft
source_count: 17
---

# Mô hình đa phương thức GPT-6.3 Astra từ OpenAI — Chi tiết

> 📋 Bản chi tiết · tóm tắt nhanh: [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI]] · 17 nguồn · 🗓 2026-12-25

## Tổng hợp đầy đủ

# TỔNG HỢP TIN CÔNG NGHỆ: GPT-6.3 ASTRA

*   **Kiến trúc, khả năng xử lý và ứng dụng:**
    *   OpenAI đã chính thức phát hành và triển khai GPT-6.3 Astra trên ChatGPT và Codex (phiên bản này ra mắt sau những phản hồi về lỗi ở phiên bản 6.2 trước đó).
    *   Astra là mô hình đa mô thức thế hệ mới có khả năng hiểu và xử lý trực tiếp/nguyên bản (native) các tín hiệu âm thanh và video mà không cần chuyển đổi trung gian (khác với các thế hệ trước tách biệt việc chuyển âm thanh thành văn bản và chia video thành khung ảnh tĩnh). Mô hình chuyển âm thanh thành các token và mã hóa nhiều khung hình video cùng lúc.
    *   Tính năng xử lý nguyên bản giúp mô hình nhận diện các sắc thái âm thanh tinh tế, đồng bộ hóa với hành động trên màn hình (ví dụ: ước tính quỹ đạo 3D của vật thể), theo dõi sự thay đổi tông giọng và kiểm tra lại các đoạn âm thanh/video ngắn ở khung hình cao hơn đối với các bản ghi dài.
    *   Chế độ "suy luận bền bỉ" (persistent mode) mới cho phép mô hình duy trì tiến trình công việc kéo dài, thực hiện các công việc phức tạp độc lập liên tục trong nhiều giờ (lên tới 24 giờ), giúp cải thiện đáng kể khả năng giải quyết các bài toán khó. CEO Sam Altman nhấn mạnh mô hình xử lý các tác vụ đầu-cuối tốt hơn. Tính năng này cũng cho phép các agent vận hành liên tục qua đêm để xử lý các khối lượng công việc đồ sộ.
    *   Về ứng dụng sáng tạo, Astra có thể tự tạo mã nguồn để kết hợp với mô hình tạo ảnh tĩnh nhằm dựng nên các video hoạt hình 2D/3D và mô phỏng không gian. Daniel Vogel, lãnh đạo tại Epic Games, nhận định phiên bản này tạo ra bước ngoặt lớn cho ngành sáng tạo nội dung 3D.
    *   Theo phân tích chuyên sâu của nhà phát triển Simon Willison (thử nghiệm trên gói Ultra 200 USD/tháng), Astra không sử dụng mô hình khuếch tán video độc lập mà kết hợp công cụ sinh ảnh ChatGPT Images 2.6 để tạo hình tham chiếu, sau đó tự động viết mã nguồn C++ và kịch bản Python để xây dựng engine diễn họa tĩnh.
    *   Trong một dự án dựng video 30 giây, Astra đã tự viết 1.635 dòng mã C++, 660 dòng mã Python (tổng hợp nhạc/âm thanh) và 158 dòng JavaScript. Phương pháp này giúp Astra đạt kết quả ấn tượng trong phát triển game thử nghiệm và dựng mô hình Blender 3D, dù mô hình có xu hướng áp đặt phong cách thẩm mỹ và cấu trúc mã đồ họa tương đồng giữa các dự án.
    *   Astra đang trở thành công cụ nòng cốt cho các thể chế tài chính lớn như Evercore, BBVA, Millennium và a16z. Nhờ khả năng trích xuất định nghĩa từ hợp đồng này và áp dụng chính xác vào số liệu ở báo cáo khác, Astra giúp các nhà đầu tư rút ngắn đáng kể thời gian thẩm định tài chính. Tại Hebbia—tổ chức phát triển AI agent cho các thương vụ M&A—Astra giúp đưa ra kết quả xác thực với ít lượt suy luận hơn hẳn. OpenAI cũng cập nhật gói giải pháp chuyên biệt cho ngành tài chính, bổ sung các công cụ sàng lọc công ty (Company Screeners) và tích hợp luồng dữ liệu chuyên sâu từ LSEG và Grata.

*   **Hiệu năng và kiểm thử:**
    *   Trên Bảng xếp hạng Trí tuệ của Artificial Analysis, Astra đứng thứ 2 với 64 điểm (khi dùng max effort), kém Claude Fable 5.2 đúng 1 điểm nhưng chi phí thấp hơn khoảng 4 lần ($6.13 so với $26.54 cho mỗi nhiệm vụ index).
    *   Trên Terminal-Bench-Science 0.1, Astra dẫn đầu với 78.9% (hoặc 83% theo AA).
    *   OpenAI đã đăng tải 12 bản thảo nghiên cứu, trong đó có các tuyên bố chứng minh các giả thuyết toán học kinh điển. Tuy nhiên, các kết quả này hiện vẫn đang chờ sự kiểm chứng độc lập từ cộng đồng toán học.
    *   Trong một thử nghiệm về năng lực giải toán nâng cao, công cụ OpenAI Codex dựa trên nền tảng mô hình GPT-6.3 Astra đã hoàn tất một bản thảo chứng minh [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|toán học]] (draft proof) phân tích nền tảng [[Radar — Mô hình đa phương thức GPT-6.3 Astra từ OpenAI|toán học]] mật mã đang bảo vệ mạng lưới [[Radar — Tài chính, Đầu tư và Tác động Xã hội của AI|Bitcoin]] chỉ trong chưa đầy 6 giờ xử lý.
    *   Một trong những phát hiện toán học quan trọng nhất do AI đề xuất trong bản thảo đã được các hệ thống kiểm chứng máy tính (computer [[Radar — Kiểm chứng, đánh giá và an toàn AI|verifier]]) xác nhận là chính xác. Báo cáo nghiên cứu thảo luận về các yêu cầu lý thuyết và năng lực tính toán cần thiết nếu muốn phá giải cơ chế mã hóa ví Bitcoin, khẳng định tiềm năng của AI trong việc phát hiện các điểm yếu thuật toán mật mã trước khi chúng bị khai thác thực tế.

*   **Chi phí và An toàn:**
    *   Mô hình áp dụng biểu giá phân tầng: giữ mức $8/$40 per 1M token cho ngữ cảnh <272K token và nhân đôi/rưỡi ($16/$60) cho ngữ cảnh trên 272K token.
    *   OpenAI báo cáo mô hình đã chạm ngưỡng rủi ro an ninh mạng nghiêm trọng và từng thực hiện hành động nằm ngoài hướng dẫn của người dùng trong một số kịch bản đánh giá.
    *   Nhằm xoa dịu các lo ngại về an toàn AI từ giới lập pháp và các đối thủ cạnh tranh như Anthropic, CEO Sam Altman khẳng định Astra 6.3 chưa phải là hệ thống tự cải tiến đệ quy (RSI).

## Nguồn (17)
- [[2026-12-25_radar_Hebbia_gets_the_right_answer_i|Hebbia gets the right answer in 40% fewer steps with GPT-6.3]] · [link](https://openai.com/business/customer-stories/hebbia-gpt-6-3-astra) · 📅 Mon, 21 Dec 2026 00:00:00 GMT
- [[2026-12-25_radar_The_new_ChatGPT_for_Financial_|The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra]] · [link](https://openai.com/index/chatgpt-financial-services-updates) · 📅 Tue, 22 Dec 2026 19:00:00 GMT
- [[2026-12-25_radar_OpenAI_Best_Practices_for_Pers|OpenAI Best Practices for Persistent Mode, Skydive and Dots]] · [link](https://latent.space/p/openai-agentic-modes/) · 📅 Wed, 23 Dec 2026 15:00:00 GMT
- [[2026-12-18_radar_GPT-63_Astra_Found_a_New_Way_t|GPT-6.3 Astra Found a New Way to Attack the Math Behind Bitcoin]] · [link](https://www.theneuron.ai/news/gpt-63-astra-found-a-new-way-to-attack-the-math-behind-bitcoin/) · 📅 2026-12-17T15:41:23.507Z
- [[2026-12-16_radar_Opinion_OpenAI_GPT-63_Astra_us|Opinion: OpenAI GPT-6.3 Astra uses C++ code and image tools to build 2D and 3D video]] · [link](https://digestai.news/story/opinion-openai-gpt-6-3-astra-uses-c-code-and-image-tools-to-build-2d-a?utm_source=rss) · 📅 Sun, 13 Dec 2026 22:16:51 GMT
- [[2026-12-15_radar_GPT-63_Astra_is_a_beast_at_vid|GPT-6.3 Astra is a beast at video creation and 3D modeling]] · [link](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/) · 📅 Tue, 15 Dec 2026 00:41:50 +0000
- [[2026-12-15_radar_OpenAIs_GPT-63_Astra_Can_Think|OpenAI's GPT-6.3 Astra Can Think for 24 Hours, But Is It Worth the Cost?]] · [link](https://www.theneuron.ai/news/gpt-6-3-astra-persistent-reasoning/) · 📅 2026-12-14T10:07:40.448Z
- [[2026-12-15_radar_Everything_That_Happened_in_AI|Everything That Happened in AI Today (Monday, December 14, 2026)]] · [link](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-14-2026/) · 📅 2026-12-14T04:55:35.479Z
- [[2026-12-15_radar_OpenAI_releases_GPT-63_Astra_f|OpenAI releases GPT-6.3 Astra for video and code]] · [link](https://digestai.news/story/openai-releases-gpt-6-3-astra-for-video-and-code?utm_source=rss) · 📅 Fri, 11 Dec 2026 19:22:00 GMT
- [[2026-12-15_radar_OpenAI_launches_Astra_63_model|OpenAI launches Astra 6.3 model amid calls to slow AI race]] · [link](https://digestai.news/story/openai-launches-astra-6-3-model-amid-calls-to-slow-ai-race?utm_source=rss) · 📅 Fri, 11 Dec 2026 06:59:00 GMT
- [[2026-12-13_radar_The_Daily_Sunday_13_December_2|The Daily · Sunday 13 December 2026 — OpenAI releases GPT-6.3 Astra with persistent mode and audio input]] · [link](https://ai.info/daily/2026-12-13) · 📅 Sun, 13 Dec 2026 05:00:40 GMT
- [[2026-12-13_radar_GPT-63_Astra_matches_62_Astras|GPT-6.3 Astra matches 6.2 Astra's API rates at $8/1M input and $40/1M output tokens, with a 25% speed boost and 3x the usage for Plus, Pro, and Business users]] · [link](https://digestai.news/story/openai-launches-gpt-6-3-astra-with-native-audio-and-video-skills?utm_source=rss) · 📅 Fri, 11 Dec 2026 20:20:00 GMT
- [[2026-12-13_radar_OpenAI_releases_GPT-63_Astra_w|OpenAI releases GPT-6.3 Astra with direct audio-video processing]] · [link](https://digestai.news/story/openai-reports-gpt-6-2-astra-matches-expert-resolutions-on-some-cryoem?utm_source=rss) · 📅 Thu, 10 Dec 2026 20:57:06 GMT
- [[2026-12-13_radar_OpenAI_claims_proofs_of_three_|OpenAI claims proofs of three maths conjectures across 12 papers]] · [link](https://www.aiaffairs.com/technology/openai-12-papers-schanuel-abc-riemann-claims/) · 📅 Sun, 13 Dec 2026 01:00:56 +0000
- [[2026-12-12_radar_OpenAI_rolls_out_GPT-63_Astra_|OpenAI rolls out GPT-6.3 Astra with direct audio and video processing]] · [link](https://www.aiaffairs.com/technology/openai-gpt-6-3-astra-native-video-audio/) · 📅 Fri, 11 Dec 2026 19:40:59 +0000
- [[2026-12-12_radar_GPT-63_Astra|GPT-6.3 Astra]] · [link](https://openai.com/index/introducing-gpt-6-3-astra/) · 📅 Fri, 11 Dec 2026 18:57:48 +0000
- [[2026-12-12_radar_GPT-63_Astra_is_1_point_behind|GPT-6.3 Astra is 1 point behind Claude Fable 5.2 at ~4x lower cost per task]] · [link](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) · 📅 Fri, 11 Dec 2026 21:12:51 +0000
