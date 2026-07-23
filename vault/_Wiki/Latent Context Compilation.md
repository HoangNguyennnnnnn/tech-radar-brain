---
source_count: 1
sources:
- '[[2026-07-23_260221221_LatentContextCompilation|2026-07-23 260221221 LatentContextCompilation]]'
status: draft
tags:
- type/concept
type: concept
updated: '2026-07-24'
---

# Latent Context Compilation

[[Latent Context Compilation]] là một framework mới đề xuất bởi Zeju Li, Yizhou Zhou, và Qiang Xu, nhằm giải quyết vấn đề [[Context Bottleneck]] trong việc triển khai các [[Large Language Model|LLM]] với ngữ cảnh dài một cách hiệu quả. Framework này chuyển đổi quá trình xử lý ngữ cảnh từ "adaptation" sang "compilation".

**Cơ chế hoạt động:**
[[Latent Context Compilation]] sử dụng một module [[LoRA (Low-Rank Adaptation)|LoRA]] dùng một lần (disposable) làm "compiler". Module này chắt lọc các ngữ cảnh dài thành các [[Buffer Tokens]] nhỏ gọn. Các [[Buffer Tokens]] này là các "memory artifacts" không trạng thái (stateless) và có thể di động (portable), tương thích plug-and-play với các mô hình nền tảng đã đóng băng (frozen base models).

**Chiến lược tối ưu hóa:**
Điểm cốt lõi là việc giới thiệu một [[Self-aligned optimization strategy]] loại bỏ nhu cầu về các cặp QA tổng hợp (synthetic context-relevant QA pairs). Bằng cách điều chỉnh nhiệm vụ [[Context Reconstruction Task]] với các truy vấn ngẫu nhiên không liên quan đến ngữ cảnh (context-agnostic random queries), framework buộc các token đã nén phải nằm trong "instruction-following manifold" hiện có của mô hình.

**Ưu điểm nổi bật:**
*   **Giải quyết [[Context Bottleneck]]**: Giảm đáng kể độ dài đầu vào mà không ảnh hưởng đến tính toàn vẹn ngữ nghĩa.
*   **[[Data Portability]]**: Các [[Buffer Tokens]] là không trạng thái và di động, khắc phục hạn chế về trạng thái (stateful) của [[Test-Time Training (TTT)]].
*   **Hiệu suất cao**: Bảo toàn các chi tiết tinh tế (fine-grained details) và khả năng suy luận, nơi các phương pháp trước đây thường gặp khó khăn.
*   **Ngăn ngừa [[Catastrophic Forgetting]]**: Duy trì khả năng suy luận chung của mô hình, không làm suy giảm các khả năng cơ bản khi nén bộ nhớ.
*   **Không cần dữ liệu tổng hợp**: [[Self-aligned optimization strategy]] loại bỏ nhu cầu về dữ liệu QA tổng hợp đắt đỏ và có thể gây sai lệch.
*   **Tỷ lệ nén cao**: Đạt tỷ lệ nén 16x - 32x với khả năng duy trì thông tin cao hơn đáng kể so với các phương pháp dựa trên trích xuất và trọng số.

**So sánh với các phương pháp khác:**
*   **[[Amortized Compression]]**: Các phương pháp như [[LLMLingua]] hiệu quả nhưng gặp phải [[Generalization Gap]] khi xử lý ngữ cảnh ngoài phân phối (OOD).
*   **[[Test-Time Adaptation (TTA)]]**: Tập trung vào việc thích ứng mô hình với phân phối dữ liệu kiểm tra để cải thiện độ bền dự đoán, nhưng không giải quyết được vấn đề giảm chiều dữ liệu (dimensionality reduction); ngữ cảnh thô vẫn cần làm đầu vào.
*   **[[Test-Time Training (TTT)]]**: Cố gắng "ghi nhớ" nội dung ngữ cảnh vào các tham số mô hình, nhưng tạo ra "architectural friction" do biến [[Large Language Model|LLM]] thành một thực thể có trạng thái (stateful entity), làm phức tạp việc phục vụ đồng thời và tối ưu hóa [[KV Cache]]. Ngoài ra, nó có nguy cơ gây ra [[Catastrophic Forgetting]].

**Thực nghiệm:**
Các thử nghiệm với [[Llama 3.1 8B]] cho thấy [[Latent Context Compilation]] vượt trội đáng kể so với các baseline trên các tác vụ QA và tóm tắt cụ thể theo ngữ cảnh, đồng thời duy trì hiệu suất tương đương với mô hình cơ sở gốc trên các benchmark suy luận chung.

## Liên quan
- [[Lost in the Middle Problem]]
- [[KV Cache Optimization]]
- [[Structured Knowledge Compilation]]