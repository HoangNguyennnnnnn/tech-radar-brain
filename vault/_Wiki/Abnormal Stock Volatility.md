---
source_count: 1
sources:
- '[[2026-07-23_260609877_OnlineWiCER-Streaming|2026-07-23 260609877 OnlineWiCER-Streaming]]'
status: draft
summary: Chỉ báo biến động giá cổ phiếu bất thường dùng làm proxy trong Online WiCER
  để xác định tin tức quan trọng cần đưa vào tri thức của LLM.
tags:
- type/concept
type: concept
updated: '2026-07-24'
aliases: ["Biến động giá cổ phiếu bất thường"]
---

# Abnormal Stock Volatility

Abnormal Stock Volatility là một dạng cụ thể của [[Materiality Signal (ϕt)]] được sử dụng trong lĩnh vực tài chính cho khuôn khổ [[Streaming Knowledge Compilation]] và thuật toán [[Online WiCER]]. Nó đại diện cho sự biến động bất thường của giá cổ phiếu, được coi là một chỉ báo về tầm quan trọng thông tin của các tài liệu tin tức liên quan.

**Vai trò trong [[Online WiCER]]:**
Trong bối cảnh tài chính, Abnormal Stock Volatility được sử dụng làm proxy để dự đoán những tin tức nào sẽ gây ra biến động bất thường và do đó cần được đưa vào wiki của [[Large Language Model|LLM]]. Điều này cho phép "knowledge curation" (quản lý tri thức) chủ động, thay vì chỉ sử dụng tín hiệu NLP để giao dịch.

**Cách xác định và dự đoán:**
*   **Nguồn dữ liệu:** Dữ liệu giá OHLCV (Open, High, Low, Close, Volume) tần số cao từ các nguồn như Yahoo Finance được sử dụng để tính toán [[Realized Volatility]] trong 5 ngày tới.
*   **Chỉ số AVR ([[Materiality Signal and Volatility Metrics|Abnormal Volatility Ratio]]):** Chỉ số này kế thừa nền tảng của [[Realized Volatility]] và áp dụng chuẩn hóa theo mặt cắt ngang (cross-sectional normalization) để cô lập các sự kiện thông tin cụ thể của công ty khỏi các biến động thị trường chung.
*   **Mô hình dự đoán:** Một classification head nhẹ được huấn luyện trên đỉnh của một [[Llama 3.1 8B]] đã đóng băng. Mô hình này dự đoán Abnormal Stock Volatility với AUROC = 0.728 trên 76K bài báo, với phân tách thời gian nghiêm ngặt. Các bài báo được dự đoán là "material" (quan trọng) có biến động thực tế trong tương lai cao hơn 1.49 lần.
*   **Thiết kế:** Thay vì sử dụng một mô hình encoder riêng biệt cho phân loại, một classification head được huấn luyện trên cùng một [[Large Language Model|LLM]] được sử dụng để biên dịch wiki, tạo ra một kiến trúc mô hình thống nhất.

**Bối cảnh tài chính:**
*   **Vai trò nền tảng của biến động:** Biến động (volatility) có vai trò nền tảng trong tài chính định lượng, là động lực cho việc sử dụng nó làm tín hiệu quan trọng.
*   **Các mô hình liên quan:** Các mô hình như [[ARCH models]], [[GARCH models]], [[Black-Scholes model]], [[Heston model]], và [[HAR model]] đều nhấn mạnh tầm quan trọng của việc dự đoán biến động.
*   **Tin tức và biến động:** Nghiên cứu đã chỉ ra rằng văn bản tin tức dự đoán biến động cổ phiếu đáng tin cậy hơn hướng giá. Nội dung tin tức "bất thường" có thể dự báo biến động cụ thể của công ty và tổng hợp trong nhiều tháng tới.

Abnormal Stock Volatility là một ví dụ điển hình về cách một tín hiệu cụ thể, phù hợp với miền, có thể được sử dụng để thúc đẩy việc quản lý tri thức hiệu quả trong các hệ thống [[LLM Wiki Pattern by Andrej Karpathy|LLM wiki]] động.

## Liên quan
- [[Finance domain instantiation (Online WiCER)]]
- [[Materiality Signal and Volatility Metrics]]
- [[Abnormal Edit Ratio (AER)]]