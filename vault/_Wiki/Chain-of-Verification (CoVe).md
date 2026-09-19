---
source_count: 1
sources:
- '[[2026-07-23_230911495_ChainOfVerification|2026-07-23 230911495 ChainOfVerification]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
summary: "Quy trình 4 bước giúp LLM tự kiểm tra và sửa lỗi phản hồi của chính mình nhằm giảm thiểu hiện tượng ảo giác."
aliases: []
---

# Chain-of-Verification (CoVe)

Chain-of-Verification (COVE) | CoVe | [[Self-verification (LLM)]]

Chain-of-Verification (CoVe) là phương pháp cải thiện độ chính xác của [[Large Language Model]] thông qua quy trình 4 bước: phác thảo phản hồi, lập kế hoạch câu hỏi kiểm tra, trả lời độc lập và tinh chỉnh phản hồi cuối cùng.

## Phương pháp và Quy trình Thực thi

Phương pháp Chain-of-Verification (COVE) (được công bố trong nghiên cứu `arXiv:2309.11495v2` vào ngày 25/09/2023) hoạt động bằng cách yêu cầu [[Large Language Model]] tự suy xét và tự sửa lỗi phản hồi của chính mình nhằm giảm thiểu hiện tượng ảo giác thông qua 4 bước cốt lõi:
1. **Bước 1 (Drafting)**: Tạo phản hồi ban đầu dựa trên truy vấn người dùng.
2. **Bước 2 (Planning verifications)**: Lập kế hoạch kiểm tra bằng cách tạo ra một danh sách các câu hỏi xác thực nhằm tự phân tích các lỗi tiềm ẩn trong phản hồi ban đầu.
3. **Bước 3 (Executing verifications)**: Thực thi xác thực bằng cách trả lời từng câu hỏi kiểm tra một cách độc lập nhằm phát hiện các điểm mâu thuẫn hoặc sai sót. Các biến thể của bước 3 được nghiên cứu bao gồm phiên bản kết hợp (*joint*), phiên bản 2 bước (*2-step*), và phiên bản tách rời (*factored*).
4. **Bước 4 (Generating final verified response)**: Tạo phản hồi cuối cùng đã được kiểm chứng bằng cách tích hợp kết quả từ quá trình xác thực.

Bên cạnh đó, các tác giả như Agrawal et al. (2023) cũng sử dụng nhiều mẫu (multiple samples) kết hợp phát hiện tính nhất quán bằng các truy vấn trực tiếp và gián tiếp nhằm kiểm tra các tài liệu tham khảo bịa đặt. Tương tự, Cohen et al. (2023) giới thiệu phương pháp [[LM vs LM]] mô phỏng thiết lập tương tác chéo giữa hai LLM, cho thấy việc sử dụng các mâu thuẫn trong các tác vụ hỏi đáp (`QA tasks`) đem lại hiệu quả vượt trội hơn việc sử dụng điểm tin cậy (*confidence scores*) để phát hiện ảo giác.

## Kết quả Thực nghiệm và Benchmark

Hiệu quả của Chain-of-Verification (COVE) được đánh giá qua nhiều tập dữ liệu và tác vụ khác nhau:
- **Wikidata task**: Tập dữ liệu gồm 56 câu hỏi kiểm tra, mỗi câu chứa khoảng 600 thực thể vàng (*gold entities*). Llama 65B CoVe giúp tăng gấp đôi độ chính xác (*precision*) so với baseline few-shot, từ $0.17$ lên $0.36$.
- **Wiki-Category list task**: Tập dữ liệu gồm 55 câu hỏi kiểm tra, mỗi câu có khoảng 8 câu trả lời.
- **MultiSpanQA benchmark**: Tập kiểm tra gồm 418 câu hỏi với các câu trả lời ngắn gọn trong phạm vi tối đa 3 token cho mỗi mục. Llama 65B CoVe (factored) đạt điểm F1 là $0.48$, mang lại cải thiện $23\%$ so với baseline few-shot ($0.39$), trong khi Llama 65B Few-shot chỉ đạt độ chính xác $0.40$.
- **FACTSCORE trong sinh văn bản dài (Longform Generation)**: Điểm FACTSCORE tăng $28\%$ từ $55.9$ lên $71.4$ nhờ phương pháp Chain-of-Verification (CoVe) Factor + Revise.

| Mô hình / Biến thể | Tác vụ / Benchmark | Chỉ số đánh giá | Giá trị (Score) |
| :--- | :--- | :--- | :--- |
| Llama 65B Few-shot | MultiSpanQA Test | Precision | 0.40 |
| Llama 65B CoVe (factored) | MultiSpanQA Test | F1 Score | 0.48 |
| ChatGPT | Longform Generation | FACTSCORE (avg 34.7 facts) | 58.7 |
| PerplexityAI | Longform Generation | FACTSCORE (avg 40.8 facts) | 61.6 |
| Llama 65B CoVe (factor+revise) | Longform Generation (Biographies) | FACTSCORE | 71.4 |
| Llama 2 70B Chat (Clipped to 10 sentences) | Longform Generation | FACTSCORE | 42.7 (tăng từ 41.3) |

Áp dụng phương pháp Llama 65B CoVe (factored) giúp cải thiện FACTSCORE từ $60.8$ lên $63.7$ trong sinh văn bản dài so với phiên bản kết hợp (*joint CoVe*).

## Giới hạn và Quan sát Thực tế

Mặc dù Chain-of-Verification (CoVe) cải thiện mạnh mẽ độ tin cậy của [[Large Language Model]], phương pháp này vẫn tồn tại một số hạn chế:
- Chain-of-Verification (CoVe) không loại bỏ hoàn toàn hiện tượng ảo giác, nghĩa là mô hình vẫn có thể tạo ra thông tin sai lệch hoặc gây hiểu lầm.
- Quá trình tạo thêm các bước xác thực giúp tăng tính diễn giải (*interpretability*) nhưng đồng thời làm gia tăng đáng kể chi phí tính toán do phải sinh thêm số lượng lớn token.
- Theo các ví dụ giai thoại trong Phụ lục phần 9 của nghiên cứu, ChatGPT có xu hướng đồng ý với các sự kiện trong định dạng câu hỏi Có/Không bất kể chúng đúng hay sai.

Nghiên cứu liên quan còn bao gồm các công trình của Sabrina J Mielke (2022) về hiệu chỉnh ngôn ngữ, Long Ouyang (2022) về huấn luyện mô hình theo dõi chỉ dẫn với phản hồi từ con người, Weiwei Sun (2023) về học đối lập giảm ảo giác, và Jason Wei (2022) về [[Chain-of-Thought]] kích thích suy luận.

## Liên quan
- [[Hallucination (LLM)]]
- [[LLM-as-Judge Evaluation]]
- [[LLM Serving]]
- [[LLM-as-a-Judge Framework và Các Benchmark Đánh giá]]