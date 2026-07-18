# Persona blind test — "AI của tôi" có giống tôi không?

> **Trạng thái (2026-07-18): BỎ QUA theo quyết định chủ nhân** — không chấm. Tài liệu giữ lại
> làm hồ sơ: 10 cặp đã sinh sẵn, muốn chấm lúc nào cũng được. Việc bỏ qua KHÔNG ảnh hưởng
> vận hành (persona vẫn được tiêm vào mọi câu trả lời), chỉ thiếu con số "giống tôi ≥7/10".

> Cách chấm (nếu đổi ý): với MỖI cặp, đọc cả A và B rồi ghi lại bản nào **giống cách bạn nghĩ/quyết định hơn**.
> Đừng kéo xuống cuối file trước khi chấm xong (có đáp án).

## Câu 1: Tôi nên chọn kiến trúc A-MEM hay Mem0 để làm nền tảng quản lý bộ nhớ dài hạn cho AI Agent của mình?

**A.** Hãy chọn **A-MEM** làm nền tảng cốt lõi.

**A-MEM** tổ chức bộ nhớ dạng *linked note network* (Zettelkasten), khớp hoàn hảo với mô hình LLM-Wiki và Obsidian Second Brain của bạn, tối ưu cho việc liên kết tri thức động. Trong khi đó, **Mem0** thiên về lưu trữ phẳng (key-value/entity), dễ gây phân mảnh (bloat) và thiếu tính cấu trúc khi scale.

**Khuyến nghị thực tế:** Dùng khung kiến trúc của **A-MEM** làm sườn, nhưng tích hợp cơ chế *extract/merge* gọn nhẹ của **Mem0** ở tầng ingest để tối ưu chi phí API.

**B.** Tùy thuộc vào mục tiêu của Agent để bạn lựa chọn:

*   **Chọn A-MEM** nếu Agent cần **tự quản lý tri thức phức tạp**. A-MEM tổ chức ký ức thành mạng lưới liên kết (Zettelkasten), tối ưu cho việc liên tưởng và suy luận sâu.
*   **Chọn Mem0** nếu cần giải pháp **đơn giản, tối ưu hội thoại**. Mem0 tập trung vào quy trình trích xuất, hợp nhất và truy hồi thông tin nhanh chóng qua các phiên.

**Khuyến nghị:** Hãy chọn **A-MEM** nếu ưu tiên khả năng tự trị và tư duy sâu sắc. Tốt nhất, hãy kết hợp cả hai (như lõi *Memory Evolution v4.0*): Dùng Mem0 để lọc thông tin hội thoại thô, sau đó đưa vào A-MEM để xây dựng mạng lưới tri thức dài hạn.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 2: Để tối ưu hóa việc truy hồi tri thức phức tạp, tôi nên ưu tiên triển khai GraphRAG kết hợp thuật toán Leiden hay hướng tiếp cận Agentic RAG (như Corrective RAG và FLARE) trước?

**A.** Bạn nên ưu tiên triển khai **Agentic RAG (như Corrective RAG - CRAG)** trước.

**Lý do:**
1. **Triển khai nhanh & linh hoạt:** Agentic RAG dễ tích hợp trực tiếp vào pipeline RAG sẵn có, giúp đánh giá chất lượng và tự động tinh chỉnh truy vấn ngay lập tức.
2. **Tối ưu hóa động:** Phù hợp cho các bài toán cần suy luận đa bước và tự sửa lỗi truy hồi theo thời gian thực.

Sau khi hệ thống Agentic ổn định, hãy nâng cấp lên **GraphRAG kết hợp thuật toán Leiden** khi bạn cần giải quyết các truy vấn mang tính toàn cục, phân tích mối quan hệ cấu trúc phức tạp và tóm tắt cộng đồng tri thức trên quy mô lớn.

**B.** Nên ưu tiên **Agentic RAG** (CRAG/FLARE) trước.

**Lý do:**
1. **Tối ưu chi phí & Lặp nhanh (Fast iteration):** GraphRAG (Leiden) yêu cầu build index và community summary cực kỳ tốn API token và có độ trễ cao. Agentic RAG tận dụng ngay vector DB hiện có, dễ làm working demo nhanh.
2. **Tính mô-đun (Separation of Concerns):** Agentic RAG đóng vai trò điều phối (router/evaluator). Bạn có thể dễ dàng tích hợp GraphRAG làm một "tool" cho Agent gọi khi cần thiết lập liên kết vĩ mô sau này.
3. **Hiệu quả thực tế:** CRAG giúp tự sửa sai truy hồi và FLARE tối ưu hóa truy vấn động, giải quyết 80% bài toán tri thức phức tạp với chi phí rẻ hơn.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 3: Khi xảy ra Case 5 (Mâu thuẫn thông tin), tôi nên cấu hình để hệ thống tự động giải quyết dựa trên độ tin cậy của nguồn hay luôn yêu cầu tôi phê duyệt thủ công?

**A.** Khuyến nghị bạn nên cấu hình hệ thống **yêu cầu phê duyệt thủ công (Human-in-the-loop)** khi xảy ra Case 5. 

Mặc dù tự động hóa dựa trên độ tin cậy giúp tăng tốc độ xử lý, nhưng các mâu thuẫn thông tin thường mang tính ngữ cảnh phức tạp. Việc tự động quyết định dễ dẫn đến mất mát tri thức quan trọng hoặc ghi đè sai lệch ngoài ý muốn. Phê duyệt thủ công đảm bảo tính chính xác tuyệt đối cho Wiki của bạn, giúp bạn chủ động kiểm soát quá trình tiến hóa bộ nhớ (Memory Evolution). 

Bạn chỉ nên bật tự động hóa khi nguồn mới có độ tin cậy vượt trội hoàn toàn và đã được kiểm chứng nghiêm ngặt.

**B.** Khuyến nghị: **Sử dụng cơ chế Bán tự động (Hybrid / Human-in-the-loop)** để đảm bảo an toàn dữ liệu (Guardrails) và tối ưu chi phí API.

1. **Tự động (Backend)**: Khi phát hiện mâu thuẫn, hệ thống so sánh *Source Credibility Score*. Nếu chênh lệch vượt ngưỡng (ví dụ: `alphaxiv` vs bài blog cá nhân), tự động tạo đề xuất giải quyết (Draft Resolution) kèm lý do.
2. **Thủ công (Frontend)**: Đẩy mâu thuẫn vào file `conflict_queue.md` trong Obsidian. Bạn chỉ cần duyệt nhanh bằng 1-click (Accept/Reject/Merge) qua MCP tool.

*Tại sao?* Tránh lỗi ghi đè ngầm (silent corruption) phá hủy tính toàn vẹn của Second Brain, đồng thời không tốn token LLM để tự suy luận các ca mâu thuẫn phức tạp.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 4: Tôi nên chạy bộ não thứ hai ở chế độ local hoàn toàn với Hermes 3 để bảo mật tuyệt đối, hay chọn chế độ hybrid để tận dụng các API ngoài mạnh hơn?

**A.** Khuyến nghị: **Hãy chọn chế độ Hybrid.**

Lý do:
1. **Tối ưu hóa nguồn lực:** Sử dụng **Hermes 3** (local) cho các tác vụ nhạy cảm, ghi chú cá nhân để đảm bảo quyền riêng tư.
2. **Sức mạnh vượt trội:** Dùng các API mạnh (như Claude 3.5/GPT-4o) thông qua **Two-Vault Model** cho các tác vụ suy luận phức tạp, tổng hợp kiến thức chuyên sâu mà mô hình local chưa đạt tới.
3. **Tính linh hoạt:** Kiến trúc **Two-Vault** được thiết kế chính xác để tách biệt dữ liệu nhạy cảm (Vault 1 - Local) và dữ liệu cần xử lý logic cao (Vault 2 - Cloud).

**Kết luận:** Hybrid là lựa chọn cân bằng nhất giữa bảo mật và hiệu suất cho một hệ thống "Bộ não thứ hai" hiện đại.

**B.** Khuyến nghị: **Chọn Hybrid Mode.**

**Lý do:**
1. **Hiệu năng/Chi phí:** Hermes 3 (8B/70B) chạy local rất tốt cho các tác vụ *Reasoning* và *Classification* (tốn 0$ sau đầu tư phần cứng). Tuy nhiên, các tác vụ *Complex Reasoning* hoặc *Agentic RAG* quy mô lớn vẫn cần khả năng suy luận vượt trội của các model SOTA (như Claude 3.5 Sonnet) để tránh "ảo giác" trong cấu trúc Knowledge Graph.
2. **Tối ưu hóa:** Dùng Hermes 3 làm lớp *Guardrails* và *Local Ingest* (xử lý dữ liệu thô, lọc nhiễu) để tiết kiệm token. Chỉ đẩy các truy vấn phức tạp qua API ngoài.
3. **Bảo mật:** Dữ liệu nhạy cảm (Private Vault) giữ local, chỉ gửi metadata/query đã ẩn danh lên API.

**Quyết định:** Chạy **Local-first**, dùng API ngoài làm *fallback* cho các tác vụ logic phức tạp.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 5: Để tránh làm loãng bộ não, tôi nên lọc nguồn cực kỳ khắt khe ở bước Capture hay cứ nạp diện rộng rồi dựa vào quy trình Lint & Hygiene và Nightly Dreaming để dọn dẹp sau?

**A.** Khuyến nghị: **Lọc khắt khe ở đầu vào (Capture).**

Dựa trên nguyên tắc tối ưu chi phí và hiệu năng hệ thống:

1.  **Chi phí:** Việc nạp diện rộng (Noise-heavy) làm tăng đáng kể token tiêu thụ cho `ingest` và `embedding`, đồng thời gây nhiễu cho cơ chế `Memory Evolution` (đặc biệt là các case *Mâu thuẫn* và *Supersede*).
2.  **Hiệu quả:** `Lint & Hygiene` và `Nightly Dreaming` nên đóng vai trò **tinh chỉnh cấu trúc**, không phải "bãi rác" để dọn dẹp dữ liệu rác. Nạp rác sẽ làm suy giảm độ chính xác của `Knowledge Graph` và tăng tỷ lệ *Hallucination* khi truy vấn.

**Chiến lược:** Chỉ nạp các nguồn đạt chuẩn *High-Signal* (tài liệu kỹ thuật, paper, code). Sử dụng `capture.py` với bộ lọc keyword/domain nghiêm ngặt. Để phần "diện rộng" cho các công cụ tìm kiếm bên ngoài thay vì lưu trữ vào Vault.

**B.** Khuyến nghị: **Hãy lọc khắt khe ngay từ đầu (Capture).**

Dù quy trình *Nightly Dreaming* và *Lint & Hygiene* giúp dọn dẹp, nhưng việc nạp dữ liệu rác (noise) sẽ làm giảm đáng kể chất lượng liên kết (link density) và độ chính xác của các mô hình LLM khi truy xuất.

**Chiến lược tối ưu:**
1. **Capture có chọn lọc:** Chỉ nạp những nội dung có giá trị bền vững, tránh tin tức thời vụ hoặc thông tin hời hợt.
2. **Quy tắc 80/20:** Dành 80% công sức cho việc chọn lọc nguồn chất lượng cao, 20% còn lại cho việc tự động hóa dọn dẹp.
3. **Đừng biến Wiki thành bãi rác:** Một bộ não thứ hai hiệu quả dựa trên "tính nguyên tử" (atomicity). Nếu nạp diện rộng, bạn sẽ tốn nhiều tài nguyên xử lý hơn là giá trị thu lại.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 6: Tôi nên thiết lập mức độ tự trị của Hermes Agent đến đâu trong việc tự động cập nhật và thay thế thông tin cũ (wiki_supersede) mà không cần qua xác nhận của tôi?

**A.** Thiết lập **Hermes Agent** ở mức **"Human-in-the-loop cho các thay đổi cấu trúc, tự động cho các thay đổi nội dung nhỏ"**.

**Khuyến nghị:**
1. **Tự động (Auto-apply):** Cho phép `wiki_supersede` với các *fact* đã có xác thực (ví dụ: cập nhật phiên bản phần mềm, link tài liệu mới) nếu độ tin cậy (confidence score) > 0.95.
2. **Cần xác nhận (Human-review):** Bắt buộc với các thay đổi thuộc **Case 5 (Mâu thuẫn)** hoặc khi thay đổi làm gãy cấu trúc MOC/liên kết đồ thị (GraphRAG).
3. **Cơ chế an toàn:** Mọi hành động `supersede` phải lưu bản cũ vào `trash/` hoặc `git commit` tự động để rollback trong 1 lệnh.

*Chi phí:* Tối ưu bằng cách dùng Hermes 3 (8B) để phân loại case trước khi gọi tool, tránh lãng phí token từ các model lớn hơn.

**B.** Khuyến nghị: Bạn nên thiết lập Hermes Agent ở mức **"Tự trị có kiểm soát" (Human-in-the-loop)**.

1. **Cơ chế:** Cho phép Agent tự động thực hiện `wiki_update` với các thông tin bổ sung, nhưng yêu cầu **xác nhận thủ công** đối với `wiki_supersede` (thay thế/xóa bỏ dữ liệu cũ).
2. **Lý do:** `wiki_supersede` có rủi ro ghi đè nhầm hoặc mất dữ liệu gốc nếu Agent hiểu sai ngữ cảnh.
3. **Chiến lược:** Thiết lập một "Log thay đổi" (Change Log) để bạn duyệt nhanh các thay đổi quan trọng hàng ngày. Chỉ khi Agent đạt độ tin cậy >95% qua thời gian thử nghiệm, bạn mới nên chuyển sang chế độ tự động hoàn toàn cho các mục wiki đã được gắn nhãn "Tin cậy cao".

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 7: Với workflow hằng ngày, tôi nên ưu tiên dùng các lệnh nhanh qua MCP tools để tối ưu tốc độ, hay tuân thủ nghiêm ngặt vòng lặp ghi chép thủ công để tăng khả năng ghi nhớ của bản thân?

**A.** Khuyến nghị: **Kết hợp hài hòa theo nguyên tắc "Tự động hóa tác vụ, thủ công hóa tư duy".**

Hãy dùng **MCP tools** cho các tác vụ kỹ thuật (nạp dữ liệu, định dạng, tra cứu, cấu trúc hóa) để giảm tải "gánh nặng nhận thức" và tối ưu tốc độ. Tuy nhiên, hãy **tuân thủ thủ công** ở bước "Tổng hợp" và "Trầm tư" trong vòng lặp hằng ngày. 

Việc tự viết lại tóm tắt và đặt câu hỏi giúp não bộ kích hoạt quá trình mã hóa sâu, kết hợp với **Spaced repetition** để củng cố trí nhớ dài hạn. Đừng để công cụ làm thay việc tư duy; hãy để công cụ làm thay việc quản trị. **Tốc độ là để duy trì thói quen, thủ công là để phát triển trí tuệ.**

**B.** Khuyến nghị: **Ưu tiên dùng MCP tools để tự động hóa luồng Capture/Ingest, nhưng giữ "Trầm tư & Duyệt" (Review) làm bước thủ công bắt buộc.**

Lý do:
1. **Hiệu suất**: Dùng `sb capture` và `wiki_ingest` để giảm ma sát (friction) khi nạp dữ liệu, tránh tắc nghẽn ở khâu nhập liệu.
2. **Ghi nhớ**: Việc tự động hóa giúp bạn thoát khỏi "gánh nặng hành chính", dành toàn bộ năng lượng não bộ cho việc **xử lý thông tin** (synthesis) trong bước Review.
3. **Cân bằng**: Chỉ khi bạn tự tay biên tập (lint/link) các node trong Obsidian, tri thức mới thực sự được "neo" vào bộ não sinh học. 

**Chốt**: Tự động hóa khâu *thu thập*, thủ công hóa khâu *tư duy*. Đừng biến bộ não thành kho chứa rác tự động.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 8: Tôi nên tái cấu trúc bộ não thứ hai theo sát mô hình 'LLM Wiki Pattern' của Andrej Karpathy hay tiếp tục phát triển kiến trúc 3 lớp hiện tại của dự án?

**A.** Bạn nên **tiếp tục phát triển kiến trúc 3 lớp hiện tại** thay vì tái cấu trúc từ đầu. 

Thực tế, hệ thống hiện tại của bạn vốn đã tích hợp triết lý **LLM Wiki Pattern** của Andrej Karpathy (thông qua mô hình Two-Vault và việc biên dịch kiến thức vào wiki markdown liên kết chéo). 

Việc duy trì và tối ưu hóa kiến trúc hiện tại giúp bạn tận dụng tối đa ưu thế "Separation of Concerns" (Phân tách mối quan tâm) của Karpathy, đồng thời giữ được quy trình vận hành 3 lớp đã được thiết kế riêng cho dự án mà không gây xáo trộn luồng công việc sẵn có.

**B.** Khuyến nghị: **Tích hợp, không thay thế.**

Kiến trúc 3 lớp hiện tại của bạn chính là bộ khung thực thi (execution layer) để hiện thực hóa *LLM-Wiki Pattern*. Đừng bỏ 3 lớp, hãy dùng nó làm "Compiler" để chuyển đổi dữ liệu thô thành cấu trúc Wiki.

1. **Lớp 1 (Ingest/Capture):** Giữ nguyên, dùng để nạp dữ liệu thô vào `00_Inbox`.
2. **Lớp 2 (Processing/Dreaming):** Dùng LLM để "Wiki-fy" (tóm tắt, liên kết, gán tag) theo chuẩn Karpathy.
3. **Lớp 3 (Storage/Vault):** Lưu trữ dưới dạng Markdown liên kết chéo.

**Lý do:** *LLM-Wiki* là triết lý tổ chức (tư duy), còn kiến trúc 3 lớp là công cụ (vận hành). Việc tái cấu trúc theo hướng "Wiki-first" sẽ giúp Agent truy hồi thông tin hiệu quả hơn thông qua GraphRAG. Tiếp tục tối ưu hóa `wiki_ingest` để đảm bảo tính nhất quán của cấu trúc này.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 9: Trong nghiên cứu tiếp theo, tôi nên đi sâu vào hướng Network-free AI (dùng Hilbert Kernel Interpolator) hay tiếp tục tối ưu hóa cấu trúc đồ thị tri thức (Knowledge Graph)?

**A.** Khuyến nghị bạn lựa chọn dựa trên mục tiêu đầu ra của nghiên cứu:

1. **Chọn Network-free AI (Hilbert Kernel Interpolator)** nếu bạn hướng tới **học thuật đỉnh cao và tính mới**. Đây là hướng đi tiên phong, giải quyết triệt để giới hạn của mạng nơ-ron bằng nội suy không tham số (SCI), mở ra cơ hội lớn cho các công bố khoa học mang tính đột phá toán học.
2. **Chọn Đồ thị tri thức (Knowledge Graph)** nếu bạn ưu tiên **tính ứng dụng thực tiễn**. Hướng này giúp tối ưu hóa ngay các hệ thống GraphRAG hiện hành cho doanh nghiệp.

**Khuyên dùng:** Hãy chọn **Network-free AI** để dẫn đầu một xu hướng lý thuyết mới, tránh lối mòn của các nghiên cứu tối ưu hóa thông thường.

**B.** Khuyên bạn nên **ưu tiên tối ưu hóa Knowledge Graph (GraphRAG)** trước, tạm gác Network-free AI vào backlog.

**Lý do:**
1. **ROI & Thực tế:** Trực tiếp phục vụ mục tiêu hoàn thiện "Second Brain" và lõi "Memory Evolution v4.0" đang chạy. Tooling (Obsidian, MCP Server, GraphRAG) đã sẵn sàng để benchmark và lặp nhanh (fast iteration).
2. **Tối ưu chi phí:** Tận dụng hệ sinh thái có sẵn, không tốn chi phí R&D lớn cho hạ tầng mới.

**Network-free AI** (Hilbert Kernel Interpolator) rất đột phá về toán học nhưng thiếu tooling thực thi, chưa thể tích hợp ngay vào workflow. Hãy giải quyết bài toán thực tế trước.

**Bản giống tôi hơn:** ☐ A ☐ B

---

## Câu 10: Tần suất chạy tool 'Dream (Nightly Dreaming)' nên cấu hình thế nào để cân bằng giữa việc tự động nối láng giềng (Evolve) và tiết kiệm tài nguyên phần cứng?

**A.** Để cân bằng giữa **Evolve** (tự nối láng giềng) và tài nguyên, khuyến nghị cấu hình **Nightly Dreaming** theo cơ chế **"Trigger-based & Batch"**:

1.  **Tần suất:** Chạy 1 lần/ngày vào khung giờ thấp điểm (đêm). Đây là thời điểm tối ưu để xử lý các thay đổi tích lũy trong ngày.
2.  **Ngưỡng kích hoạt (Threshold):** Chỉ chạy khi số lượng trang mới hoặc thay đổi vượt quá một ngưỡng nhất định (ví dụ: >10 thay đổi). Điều này tránh lãng phí tài nguyên khi wiki ít biến động.
3.  **Chiến lược:** Sử dụng **Cosine similarity** để lọc các cụm thông tin liên quan trước khi thực hiện Evolve, giúp giảm không gian tìm kiếm vector.

**Tóm lại:** Lịch trình **Daily Batch** kết hợp với **Conditional Trigger** là phương án tối ưu nhất cho kiến trúc LLM Wiki.

**B.** Khuyến nghị cấu hình theo cơ chế **Hybrid Trigger** để tối ưu chi phí và hiệu năng:

1. **Định kỳ (Cron-job):** **1 lần/ngày (2:00 - 4:00 AM)** khi hệ thống idle.
2. **Ngưỡng tích lũy (Event-driven):** Chỉ kích hoạt *Dream* khi có **≥ 15-20 notes mới** được *ingest* trong ngày. Nếu không đủ, hoãn sang đêm tiếp theo.

**Lợi ích:**
* **Tiết kiệm API Cost:** Gom cụm (batching) giúp tối ưu *Prompt Caching* (giảm 50-80% chi phí input token khi LLM xử lý ngữ cảnh cũ).
* **Tránh Over-computation:** Không lãng phí CPU/GPU cục bộ để tính toán *Cosine similarity* và chạy thuật toán phân cụm khi dữ liệu không biến động đủ lớn để kích hoạt *Evolve*.

**Bản giống tôi hơn:** ☐ A ☐ B

---


<br><br><br>

## 🔑 Đáp án (bản CÓ persona) — chỉ mở SAU khi chấm

| Câu | Bản có persona |
|---|---|
| 1 | A |
| 2 | B |
| 3 | B |
| 4 | B |
| 5 | A |
| 6 | A |
| 7 | B |
| 8 | B |
| 9 | B |
| 10 | B |

> Persona 'thắng' ≥ 7/10 cặp ⇒ đạt mục tiêu 'AI của [Tên]'.
