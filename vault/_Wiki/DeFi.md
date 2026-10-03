---
aliases:
- DeFi
- decentralized finance
- tài chính phi tập trung
source_count: 2
sources:
- 2026-05-29_Lo_trinh_hoc_tap_Crypto_Blockchain_toan_dien
- 2026-10-03_Decentralized_finance_-_Wikipedia
status: draft
tags:
- type/concept
type: concept
updated: '2026-10-04'
summary: DeFi (tài chính phi tập trung) cung cấp công cụ và dịch vụ tài chính qua smart contract trên
  blockchain công khai, giảm phụ thuộc vào trung gian như môi giới, sàn giao dịch, ngân hàng.
---

# DeFi

**DeFi** (Decentralized Finance — tài chính phi tập trung) cung cấp công cụ và dịch vụ tài chính qua **smart contract** trên một [[Blockchain]] có thể lập trình và không cần cấp phép (permissionless), nhờ đó giảm nhu cầu trung gian như môi giới, sàn giao dịch hay ngân hàng. Người dùng có thể cho vay/vay, đầu cơ biến động giá bằng phái sinh, giao dịch [[Cryptocurrency|tiền mã hoá]], bảo hiểm rủi ro và nhận lãi kiểu tài khoản tiết kiệm ([Wikipedia](https://en.wikipedia.org/wiki/Decentralized_finance)).

## Đặc điểm

- **Khả năng tiếp cận:** chạy trên blockchain công khai, các ứng dụng DeFi ("dApps") cho người dùng khắp thế giới dùng dịch vụ tài chính mà không cần cơ quan trung tâm hay quy trình KYC/AML truyền thống.
- **Lập trình được và ghép được** ("money Legos"): ghép các giao thức DeFi như khối xây dựng để tạo sản phẩm tài chính tương tác được.
- **Kiến trúc nhiều lớp:** Settlement layer, Asset layer, Protocol layer, Application layer; DEX aggregator có thêm Aggregator layer để kết nối các DEX khác qua smart contract.
- **Mức phi tập trung khác nhau:** giao thức phi tập trung thật có thể là hạ tầng trung lập; phi tập trung giả khiến giao thức dễ bị thao túng, gian lận, hoặc bị quản lý như trung gian tài chính.

## Thành phần chính

- **DEX** (sàn phi tập trung) — ví dụ Uniswap.
- **Lending/borrowing** — ví dụ Aave, Compound.
- **Liquidity pool** — hồ thanh khoản do người dùng cung cấp.
- **Yield farming / liquidity mining** — từ 06/2020, Compound thưởng token COMP cho người cho vay và người vay; nền tảng khác làm theo, sinh ra kiểu đầu cơ chuyển tài sản giữa các pool và nền tảng để tối đa tổng lợi suất (lãi, phí và token thưởng).
- **Stablecoin** — xương sống thanh khoản: USDT, USDC, DAI (lộ trình học). MakerDAO (lập 2017) cho vay DAI — token neo theo đô la Mỹ — điều hành bằng smart contract; 09/2024 đổi tên thành Sky và DAI thành USDS.

## Lịch sử

Ethereum phổ biến smart contract — nền của DeFi — từ 2017. Tháng 9/2020, Bloomberg nói DeFi chiếm hai phần ba biến động giá của thị trường tiền mã hoá, tài sản thế chấp DeFi đạt $9 tỷ. Đến 2021, MakerDAO, Compound, Aave và Uniswap đẩy tổng giá trị khoá (TVL) lên hơn $180 tỷ.

## Rủi ro

- Lỗi code và hack là thách thức phổ biến; nhiều ứng dụng trả lãi cao nhưng rủi ro cao.
- Không có KYC và không đảo ngược được giao dịch → mất mật khẩu/private key là mất tài sản.
- **Impermanent loss:** nhà cung cấp thanh khoản có thể lỗ khi giá trị tương đối của cặp token đã gửi thay đổi lúc rút.
- **Rug pull:** nhà phát triển và người có ảnh hưởng quảng bá dự án rồi ôm tiền — một dạng pump-and-dump; bên cạnh đó là hacker bên ngoài lấy trộm từ dự án có lỗ hổng.

## Liên quan
- [[Blockchain]]
- [[Cryptocurrency]]
- [[NFT]]
- [[Layer 1]]
