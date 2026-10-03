---
aliases:
- Learned orchestration
- Multi-agent orchestration
- Recursive orchestration
- Orchestration model
source_count: 1
sources:
- 2026-06-23_Sakana_Fugu_Guide_2026_Pricing_API_Bench
status: draft
tags:
- type/concept
type: concept
updated: '2026-10-04'
summary: Điều phối đa tác nhân học được là dùng một mô hình ĐÃ HUẤN LUYỆN để quyết định giao việc cho
  mô hình nào và gộp kết quả, thay cho luật định tuyến viết tay; Sakana Fugu là hiện thực thương mại tiêu biểu.
---

# Điều phối đa tác nhân học được

**Multi-agent orchestration** là phối hợp nhiều mô hình AI chuyên biệt cùng giải một việc thay vì dựa vào một mô hình. Dạng **học được (learned orchestration)** giao vai điều phối cho một **orchestration model** — mô hình mà nhiệm vụ là điều phối mô hình khác, chiến lược điều phối được **học qua huấn luyện** chứ không do lập trình viên viết cứng. Sakana AI lập luận đây là biên giới tiếp theo sau việc chỉ xây mô hình to hơn: hỏi "làm sao xây bộ điều phối thông minh hơn" thay vì "làm sao xây mô hình lớn hơn". Hiện thực tiêu biểu: [[Sakana Fugu]], dựa trên [[Trinity and Conductor]] (ICLR 2026).

> Nguồn: [Sakana Fugu Guide 2026](https://sakanafugu.com/) (trang hướng dẫn độc lập).

## So với các cách định tuyến khác

| Cách | Định tuyến quyết định thế nào | Mức nhìn thấy | Hợp khi |
|---|---|---|---|
| Sakana Fugu | LLM điều phối đã huấn luyện, đệ quy | Hộp đen | Muốn kết quả frontier mà không khoá vào một nhà cung cấp |
| Thủ công / một mô hình | Chọn một mô hình và hy vọng | Đầy đủ | Quản trị đòi hỏi một nhà cung cấp |
| Router if-else | Luật viết tay | Đầy đủ | Định tuyến đơn giản, dễ đoán |
| Agent framework (LangGraph, CrewAI, AutoGen) | Đồ thị agent do người thiết kế | Đầy đủ | Đã có workflow tinh chỉnh tay; cần kiểm soát và quan sát đầy đủ |
| Kiểu OpenRouter | Chợ mô hình + định tuyến theo giá và độ trễ | Một phần | Muốn truy cập nhiều mô hình, chọn nhà cung cấp rõ ràng, so giá, có fallback |

Câu hỏi cốt lõi: **mua** điều phối (Fugu — API dạng mô hình, định tuyến học được, một endpoint) hay **tự xây** (framework). Một mô hình frontier đơn lẻ vẫn đơn giản, dễ đoán, dễ kiểm toán — tốt cho việc thẳng mà một mô hình luôn đủ tốt.

## Agent pool hoán đổi được — chống phụ thuộc một nhà cung cấp

**Agent pool** là tập mô hình worker mà bộ điều phối có thể giao việc; mô hình mới được gộp vào dần mà không phải tích hợp lại. Lập luận trung tâm của Sakana không chỉ là hiệu năng mà là **khả năng chống chịu** trước **single-vendor dependency** — rủi ro dựa vào một nhà cung cấp mà quyền truy cập có thể đổi do sự cố, đổi chính sách hay kiểm soát xuất khẩu (khi kiểm soát xuất khẩu áp lên một số mô hình frontier, quyền truy cập đổi chỉ sau một đêm).
- **Không ai gác cổng:** mô hình mới gia nhập pool không cần xin phép một nhà cung cấp nào.
- **Đi vòng sự cố:** nhà cung cấp sập hoặc bị hạn chế thì việc được phân lại cho agent còn dùng được.
- **Truy cập bền vững:** kết quả cỡ frontier mà workflow quan trọng không đặt cược vào việc một công ty luôn sẵn có.

## Điều phối đệ quy và test-time scaling

Vì bộ điều phối tự nó là một mô hình ngôn ngữ, nó có thể **gọi các instance của chính mình**: đọc đầu ra trung gian, đánh giá chiến lược điều phối đầu tiên có hiệu quả không, và chạy một lượt sửa nếu cần. Đây là cơ chế **test-time scaling** — dùng thêm tính toán lúc suy luận (như độ sâu đệ quy) cho bài khó mà không huấn luyện lại. Một bộ điều phối tương đối nhỏ, nhờ lặp trên chính kết quả vừa tạo và giao việc lại, có thể đạt câu trả lời mà cả nó lẫn bất kỳ worker đơn lẻ nào không đạt được trong một lượt.

Đánh đổi thẳng thắn: **đệ quy là chi phí đệ quy**. Việc dễ thì trả lời trực tiếp, rẻ; việc khó thì tăng độ sâu — cái khó là mô hình học được khi nào tăng độ sâu là đáng. Kiến trúc này **tích luỹ theo thời gian**: mỗi mô hình mạnh mới trong hệ sinh thái mở đều có thể vào pool, nên hệ cải thiện dần cùng hệ sinh thái thay vì phải huấn luyện lại tốn kém như mô hình nguyên khối.

## Mô hình chi phí

Lập luận kinh tế của Sakana: điều phối có thể **rẻ hơn** gọi mô hình đắt nhất cho mọi việc, bằng cách:
- **Phân rã rẻ:** bộ điều phối nhỏ chia việc trước khi có lời gọi đắt nào.
- **Leo thang có chọn lọc:** chỉ gọi mô hình frontier cho việc con thật sự cần.
- Chạy worker song song và **bỏ phiếu chỉ khi bất định cao**; tránh mô hình đắt nhất trừ khi cần.
- **Tính phí một mức:** nhiều agent cùng chạy thì trả theo mô hình cao cấp nhất, không cộng dồn.

Lưu ý: khoản tiết kiệm phụ thuộc vào việc Ultra phải đệ quy bao nhiêu lần để vượt các mô hình bên dưới.

## Ngộ nhận và thực tế

| Ngộ nhận | Thực tế |
|---|---|
| Chỉ là router if-else | Là mô hình ngôn ngữ đã huấn luyện, học chiến lược điều phối — đó là toàn bộ ý nghĩa của nghiên cứu Trinity/Conductor |
| Cần Fable 5 mới có kết quả đỉnh | Sakana tuyên bố Ultra đạt kết quả tương đương bằng cách điều phối mô hình truy cập công khai, dù Fable 5 và Mythos không có trong pool |
| Nhiều agent thì phí cộng dồn | Trả theo token: nhiều agent chạy vẫn tính một mức theo mô hình cao nhất |
| Luôn rẻ hơn một mô hình | Tiết kiệm phụ thuộc tần suất đệ quy — đo trên workload thật trước khi tin |

## Liên quan
- [[Sakana Fugu]]
- [[Trinity and Conductor]]
- [[Sakana Fugu — Đánh giá áp dụng]]
- [[AI Agent]]
- [[DynamicRouter]]
