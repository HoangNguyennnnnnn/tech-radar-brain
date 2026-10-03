---
aliases:
- blockchain
- chuỗi khối
- công nghệ chuỗi khối
source_count: 2
sources:
- 2026-05-29_Lo_trinh_hoc_tap_Crypto_Blockchain_toan_dien
- 2026-10-03_Blockchain_-_Wikipedia
status: draft
tags:
- type/concept
type: concept
updated: '2026-10-04'
summary: Blockchain là sổ cái phân tán gồm các khối nối với nhau bằng hash mật mã; mỗi khối chứa hash
  của khối trước nên dữ liệu đã ghi rất khó sửa ngược, do mạng P2P cùng tuân một giao thức đồng thuận.
---

# Blockchain

**Blockchain** (chuỗi khối) là một **sổ cái phân tán** (distributed ledger) gồm danh sách bản ghi — các **khối** (block) — ngày càng dài, nối an toàn với nhau bằng **hash mật mã**. Mỗi khối chứa hash của khối trước, một timestamp và dữ liệu giao dịch (thường biểu diễn bằng Merkle tree). Vì khối nào cũng chứa thông tin về khối trước nên chúng tạo thành một chuỗi; muốn sửa dữ liệu trong một khối đã ghi thì phải sửa **mọi khối sau nó** và được mạng đồng thuận chấp nhận — nên giao dịch rất khó bị sửa ngược ([Wikipedia](https://en.wikipedia.org/wiki/Blockchain)).

## Đặc điểm cốt lõi

- **Sổ cái phân tán, ngang hàng:** thường do một mạng máy tính P2P quản lý như sổ cái công khai; các node cùng tuân một giao thức đồng thuận để thêm và xác thực khối mới.
- **Bất biến (gần như):** bản ghi blockchain không phải *không thể* sửa — fork vẫn xảy ra được — nhưng blockchain được coi là an toàn từ thiết kế, một hệ phân tán có khả năng chịu lỗi Byzantine cao.
- **Minh bạch:** lộ trình học coi "sổ cái phân tán, tính bất biến, sự minh bạch" là ba ý phải hiểu đầu tiên.
- **Không cần bên trung gian tin cậy:** blockchain trong Bitcoin là đồng tiền số đầu tiên giải được bài toán **chi tiêu hai lần** (double-spending) mà không cần cơ quan tin cậy hay máy chủ trung tâm.
- **Công khai và riêng tư:** blockchain công khai được dùng rộng rãi cho tiền mã hoá; blockchain riêng (permissioned) được đề xuất cho doanh nghiệp — Computerworld gọi việc quảng bá blockchain riêng thiếu mô hình bảo mật là "dầu rắn", trong khi người khác cho rằng blockchain permissioned thiết kế cẩn thận có thể phi tập trung và an toàn hơn trên thực tế.

## Cơ chế đồng thuận

Lộ trình học liệt kê hai cơ chế cơ bản: **Proof of Work (PoW)** và **Proof of Stake (PoS)** (chi tiết hơn ở [[Cryptocurrency]]). Các blockchain đời đầu dựa vào node **đào** (mining) tốn nhiều năng lượng để xác thực giao dịch, gom vào khối rồi phát khối đã xong cho các node khác.

## Lịch sử

| Năm | Mốc |
|---|---|
| 1982 | David Chaum đề xuất giao thức giống blockchain trong luận án |
| 1991 | Stuart Haber và W. Scott Stornetta mô tả chuỗi khối bảo mật bằng mật mã để timestamp tài liệu không thể bị giả |
| 1992 | Haber, Stornetta, Dave Bayer đưa Merkle tree vào, gom nhiều chứng nhận tài liệu vào một khối |
| 1995– | Công ty Surety của họ đăng hash chứng nhận lên The New York Times hằng tuần |
| 2008 | Satoshi Nakamoto (bút danh) khái niệm hoá blockchain phi tập trung đầu tiên — timestamp khối kiểu Hashcash không cần bên tin cậy ký, thêm tham số độ khó để ổn định tốc độ thêm khối ([[Bitcoin Whitepaper]]) |
| 2009 | Nakamoto hiện thực nó làm sổ cái công khai của Bitcoin |
| 08/2014 | File blockchain Bitcoin đạt 20 GB |
| 2016 | "block" + "chain" phổ biến thành một từ *blockchain*; Accenture ước tỉ lệ chấp nhận trong dịch vụ tài chính 13.5% |
| 05/2018 | Gartner: chỉ 1% CIO có chấp nhận blockchain, 8% đang lên kế hoạch/thử nghiệm |
| 2024 | Blockchain Bitcoin vượt 600 GB |

## Mật mã học cơ bản

- **Public key & private key:** cặp khoá bất đối xứng để ký và xác minh giao dịch.
- **[[Seed Phrase]]** (12/24 từ): chuỗi từ khôi phục ví. Quy tắc vàng của lộ trình học: **không bao giờ** chia sẻ private key hay seed phrase cho bất kỳ ai dưới bất kỳ hình thức nào.

## Kiến trúc phân lớp

- **[[Layer 1]] (L1):** blockchain nền tảng, ví dụ Ethereum.
- **[[Layer 2]] (L2):** giải pháp mở rộng chạy trên L1, ví dụ Arbitrum, Optimism, Base.

## Liên quan
- [[Cryptocurrency]]
- [[DeFi]]
- [[Bitcoin Whitepaper]]
- [[Seed Phrase]]
- [[Layer 1]]
- [[Layer 2]]
