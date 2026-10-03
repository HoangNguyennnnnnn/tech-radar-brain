---
aliases:
- Fugu
- Fugu Ultra
- Sakana AI Fugu
source_count: 1
sources:
- 2026-06-23_Sakana_Fugu_Guide_2026_Pricing_API_Bench
status: draft
tags:
- type/entity
type: entity
updated: '2026-10-04'
summary: Sakana Fugu là API điều phối đa tác nhân của Sakana AI (Tokyo) — một mô hình ngôn ngữ được huấn
  luyện để tự quyết định gọi mô hình chuyên gia nào, rồi gộp kết quả thành một câu trả lời; có 2 bản Fugu và Fugu Ultra.
---

# Sakana Fugu

**Sakana Fugu** là sản phẩm chủ lực của **Sakana AI** (phòng nghiên cứu AI ở Tokyo): một **hệ điều phối đa tác nhân (multi-agent orchestration) trình diện như một mô hình duy nhất**. Thay vì người dùng tự chọn một mô hình, một nhà cung cấp và một chiến lược dự phòng cho từng việc, Fugu cung cấp **một API** điều phối cả đội mô hình chuyên gia phía sau. Bản thân Fugu là một mô hình ngôn ngữ **đã học** khi nào nên giao việc, gọi agent nào và gộp kết quả ra sao — không phải bộ định tuyến if-else viết tay.

> Nguồn: [Sakana Fugu Guide 2026](https://sakanafugu.com/) — trang hướng dẫn **độc lập, không liên kết chính thức** với Sakana AI (kiểm tra lần cuối 23/6/2026). Giá, tên mô hình, khu vực hỗ trợ cần đối chiếu trang chính thức. Cơ chế điều phối và so sánh: [[Điều phối đa tác nhân học được]]; đánh giá khi áp dụng: [[Sakana Fugu — Đánh giá áp dụng]]; nền tảng nghiên cứu: [[Trinity and Conductor]].

## Tóm tắt nhanh

| Mục | Giá trị |
|---|---|
| Loại | API điều phối đa tác nhân |
| Hãng | Sakana AI (Tokyo) |
| Mô hình | Fugu (cân bằng) và Fugu Ultra (chất lượng tối đa) |
| Giao diện | Endpoint tương thích OpenAI |
| Gói tháng | $20 / $100 / $200 |
| Trả theo dùng | $5 input / $30 output mỗi 1M token (Ultra) |
| Nền tảng nghiên cứu | Trinity và The Conductor (ICLR 2026) |
| Lưu ý | Chưa khả dụng ở EU/EEA trong khi hoàn tất GDPR |

## Một yêu cầu đi qua Fugu thế nào

1. **Prompt tới** một endpoint tương thích OpenAI, như gọi mô hình thường.
2. **Fugu quyết định:** trả lời trực tiếp, hay chia thành việc con.
3. **Lập đội:** việc phức tạp thì chọn mô hình chuyên gia tốt nhất cho từng việc con, cân bằng chất lượng và chi phí.
4. **Điều phối và kiểm tra:** giao việc, kiểm kết quả, có thể làm lại bước nào trông sai.
5. **Một câu trả lời:** tổng hợp công việc của các chuyên gia thành một phản hồi.

Fugu còn đọc được chính đầu ra của mình và quyết định thử chiến lược điều phối tốt hơn — **recursive orchestration** — mà không cần huấn luyện lại (chi tiết ở [[Điều phối đa tác nhân học được]]).

## Fugu và Fugu Ultra

Hai mô hình sau cùng một API, đổi bằng **một tham số**; mọi gói đăng ký đều có cả hai.

| | **Fugu** (Balanced) | **Fugu Ultra** (Max Quality) |
|---|---|---|
| Tối ưu cho | Hiệu năng mạnh + độ trễ thấp — mặc định cho việc hằng ngày | Chất lượng tối đa cho bài toán khó, nhiều bước |
| Dùng cho | Hỗ trợ code, chat tương tác, code review, việc cần câu trả lời nhanh và chắc | Nghiên cứu AI, phân tích bảo mật, điều tra bằng sáng chế (người dùng sớm) |
| Đặc điểm | Dẫn đầu ở tác vụ suy luận ngữ cảnh dài; cho phép **loại agent khỏi pool** vì tuân thủ | Điều phối pool chuyên gia sâu hơn, đổi lại thời gian phản hồi; "ngang hàng các mô hình frontier hàng đầu" |
| Pool agent | Có thể opt-out từng agent | Pool cố định |

Quy tắc ngón tay cái: mặc định dùng Fugu cho việc tương tác, nhạy độ trễ; chuyển sang Fugu Ultra khi độ đúng và độ sâu quan trọng hơn tốc độ.

## Giá

| Gói | Giá | Mức dùng |
|---|---|---|
| Standard | $20/tháng | Dùng cá nhân nhẹ; cả Fugu và Fugu Ultra |
| Pro | $100/tháng | **10×** usage của Standard |
| Max | $200/tháng | **20×** usage của Standard; việc nặng, chạy lâu, thường xuyên |

**Trả theo token (Fugu Ultra)** — khi nhiều agent cùng chạy, phí **không cộng dồn**: tính một mức theo mô hình cao cấp nhất tham gia.

| Mỗi 1M token | Ngữ cảnh chuẩn | Ngữ cảnh trên 272K |
|---|---|---|
| Input | $5.00 | $10.00 |
| Output | $30.00 | $45.00 |
| Cached input | $0.50 | $1.00 |

Ưu đãi ra mắt: đăng ký trước cuối tháng 7/2026 được tặng tháng thứ hai cùng gói (theo thông báo công khai của Sakana AI).

## Benchmark (số do hãng công bố)

Sakana AI định vị Fugu Ultra ngang các mô hình bị kiểm soát xuất khẩu như Fable 5 và Mythos Preview — dù hai mô hình này **không** có trong pool của Fugu vì không truy cập công khai được. Coi là chỉ báo định hướng, không phải bảo đảm.

| Benchmark | Đo gì | Fugu | Fugu Ultra |
|---|---|---|---|
| SWE Bench Pro | Việc kỹ thuật phần mềm thật | 59.0 | 73.7 |
| LiveCodeBench v6 | Lập trình thi đấu | 92.9 | 93.2 |
| GPQA Diamond | Suy luận khoa học cấp sau đại học | 95.5 | 95.5 |
| Humanity's Last Exam | Suy luận khó, phạm vi rộng | 47.2 | 50.0 |
| AutoResearch (BPB) | Nghiên cứu ML dạng agent (thấp hơn là tốt) | — | 0.9774 |

Nhà bình luận độc lập lưu ý: các so sánh đôi khi trộn thiết lập đánh giá khác nhau, và pool của Fugu gồm hỗn hợp **không công bố** các mô hình đóng và mở.

## Dùng API

Fugu nói định dạng OpenAI Chat Completions, nên ai đang dùng GPT, Claude hay Gemini chỉ cần đổi endpoint:
1. Lấy API key từ Sakana AI console.
2. Đặt base URL theo console (đừng chép từ blog cũ).
3. Bắt đầu với Fugu, đẩy việc khó lên Fugu Ultra.
4. Ghi log token, độ trễ, lỗi, chất lượng trước khi mở rộng.
5. Dùng agent opt-out nếu có ràng buộc dữ liệu/quyền riêng tư/tuân thủ.

```python
from openai import OpenAI
import os
client = OpenAI(
    api_key=os.environ["SAKANA_API_KEY"],
    base_url=os.environ["SAKANA_BASE_URL"],
)
response = client.chat.completions.create(
    model="fugu-ultra-20260615",
    messages=[{"role": "user", "content": "Review this pull request and list risks."}],
)
print(response.choices[0].message.content)
```

## Con đường dẫn tới Fugu

| Mốc | Nội dung |
|---|---|
| R1 — Evolutionary model merging | Ghép các mô hình mã nguồn mở đa dạng tạo ra năng lực không mô hình nào có riêng |
| R2 — The AI Scientist, ShinkaEvolve | Các agent phối hợp chạy trọn chu trình nghiên cứu khoa học; tìm kiếm tiến hoá trên chương trình do LLM sinh |
| R3 — AB-MCTS | Nhiều mô hình frontier hợp tác qua tìm kiếm cây vượt xa từng mô hình riêng ở suy luận khó |
| 04/2026 | Mở đăng ký beta Fugu dưới dạng API tương thích OpenAI |
| ICLR 2026 | Công bố [[Trinity and Conductor]] — hình thức hoá điều phối học được |
| Ra mắt | Fugu và Fugu Ultra GA; Sakana tuyên bố Ultra ngang các mô hình frontier bị kiểm soát xuất khẩu |

**Lộ trình (ý định, có thể đổi):** mở rộng pool chuyên gia (cả mô hình mở và mô hình của Sakana) cho việc chạy dài; huấn luyện + đánh giá bản Fugu mới trong khoảng **hai tuần** sau khi một mô hình frontier mới ra mắt công khai; thêm quyền kiểm soát cho người dùng ngoài agent opt-out; cải thiện dần theo hệ sinh thái mà không cần huấn luyện lại nguyên khối.

## Vì sao tên "Fugu"

*Sakana* là "cá" trong tiếng Nhật; *Fugu* là cá nóc — món đặc sản phải có tay nghề mới chế biến an toàn. Cá nóc phồng lên bằng cách hút những gì xung quanh, như Fugu phồng năng lực bằng cách kéo thêm mô hình từ pool: việc đơn giản thì gọn nhẹ, việc phức tạp thì "phồng" lên với nhiều agent hơn — sau một bề mặt duy nhất là một API. Thương hiệu này gói niềm tin của Sakana AI rằng AI mạnh sẽ là **hệ sinh thái cộng tác** chứ không phải khối đơn lẻ.

## Liên quan
- [[Trinity and Conductor]]
- [[Điều phối đa tác nhân học được]]
- [[Sakana Fugu — Đánh giá áp dụng]]
- [[AI Agent]]
- [[Frontier LLMs]]
- [[DynamicRouter]]
