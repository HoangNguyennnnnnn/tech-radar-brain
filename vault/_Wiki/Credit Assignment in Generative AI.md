---
source_count: 1
sources: ["2026-06-21_AI_without_networks"]
status: review
tags:
- type/note
type: note
updated: '2026-07-23'
summary: "Credit Assignment in Generative AI nghiên cứu vấn đề pháp lý và đạo đức trong việc xác định nguồn gốc dữ liệu huấn luyện cho đầu ra của AI tạo sinh."
aliases: ["Ghi nhận đóng góp trong AI tạo sinh"]
---

# Credit Assignment in Generative AI

**Credit Assignment in [[Công nghệ Tạo sinh|Generative AI]]** (Ghi nhận đóng góp trong [[Công nghệ Tạo sinh|AI Tạo sinh]]) là vấn đề pháp lý-đạo đức then chốt: **làm thế nào để xác định rằng đầu ra của một hệ thống [[Công nghệ Tạo sinh|AI tạo sinh]] (đoạn văn, hình ảnh, âm nhạc…) được lấy từ nguồn dữ liệu huấn luyện nào, và nên trả công (hoặc ghi công) cho ai?** [1][2][3]

## Vấn đề cốt lõi
Khi mạng nơ-ron (ANN) huấn luyện trên hàng tỷ đoạn văn, mối quan hệ giữa dữ liệu gốc và đầu ra bị che khuất qua các tầng phi tuyến phức tạp. Điều này tạo ra [4][5]:
- **Không thể truy xuất:** Khi ChatGPT viết một đoạn văn, ta không biết nó đã "sao chép" từ bài báo nào, của ai.
- **Kiện tụng bản quyền:** Nhiều vụ kiện lớn (ví dụ: New York Times kiện OpenAI) xoay quanh việc AI huấn luyện trên dữ liệu có bản quyền mà không trả tiền [1][6].
- **Đạo đức học thuật:** Ai là "tác giả" của nội dung do AI tạo ra? Người dùng, nhà phát triển, hay tác giả dữ liệu gốc? [2][7]

## Giải pháp từ [[Network-free AI]]
Trong bài nghiên cứu arXiv:2106.03354, nhóm tác giả đề xuất rằng phương pháp [[Hilbert Kernel Interpolator]] giải quyết vấn đề credit assignment một cách triệt để [8]:
- **Trọng số minh bạch:** Mỗi điểm dữ liệu huấn luyện được gán một trọng số $w_i(x)$ cụ thể khi đóng góp vào một dự đoán.
- **Định lượng được:** Ta có thể nói chính xác: "Kết quả này gồm 30% từ dữ liệu của tác giả A, 25% từ tác giả B,..." Từ đó có thể tính toán tiền bản quyền một cách công bằng.
- **Entropy giám sát:** Sử dụng entropy của trọng số để phát hiện khi hệ thống đang "sao chép" (copying behavior) từ một nguồn duy nhất thay vì tổng hợp từ nhiều nguồn.

## Quy định pháp lý hiện hành
- **EU AI Act:** Yêu cầu các nhà phát triển mô hình AI công khai tóm tắt chi tiết nội dung huấn luyện [9].
- **Fair Use (Mỹ):** Vẫn đang tranh cãi liệu huấn luyện trên dữ liệu có bản quyền có thuộc "sử dụng hợp lý" không [1].
- **Data Provenance Standards:** Các sáng kiến như *Data Provenance Initiative* (MIT) nhằm xây dựng chuẩn theo dõi nguồn gốc dữ liệu [10].

---
**Nguồn tham khảo:**
- [1] [U.S. Copyright Office](https://copyright.gov/)
- [2] [4Open Science](https://4open.science/)
- [3] [SciTePress](https://scitepress.org/)
- [4] [RPCLegal](https://rpclegal.com/)
- [5] [arXiv](https://arxiv.org/)
- [6] [ItsArtLaw](https://itsartlaw.org/)
- [7] [WomenInAI](https://womeninai.co/)
- [8] [arXiv:2106.03354](https://arxiv.org/html/2106.03354v3)
- [9] [ItsArtLaw](https://itsartlaw.org/) — EU AI Act
- [10] [MIT Data Provenance Initiative](https://mit.edu/)