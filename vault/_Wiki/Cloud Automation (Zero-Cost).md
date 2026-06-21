---
source_count: 0
sources: []
status: draft
tags:
- type/note
type: note
updated: '2026-06-20'
---

# Cloud Automation (Zero-Cost)

**Cloud Automation (Zero-Cost)** là giải pháp đưa các tác vụ tự động hóa của Second Brain (như [[Nightly Dreaming (LLM Wiki)]], `wiki_lint`, sinh Flashcards) lên đám mây để chạy ngay cả khi máy tính của bạn đã tắt, mà **không tốn bất kỳ chi phí nào**.

## Tại sao chọn GitHub Actions?
Trong kiến trúc [[SOTA Second Brain v3.0]], toàn bộ hệ thống đã được thiết kế Local-first (Markdown) và dùng [[Gemini API Free Tier]]. Điều này cực kỳ phù hợp với **GitHub Actions**:
- **Miễn phí hoàn toàn:** GitHub cấp **2.000 phút chạy miễn phí mỗi tháng** cho các Repository bảo mật (Private Repo).
- **Đủ dùng:** Một quy trình "Nightly Dreaming" chạy qua Gemini API thường chỉ mất 3–5 phút. Nếu chạy mỗi đêm (30 ngày), bạn chỉ tốn khoảng 150 phút/tháng — quá nhỏ so với mức 2.000 phút cho phép.
- **Không cần VPS/Server:** Bạn không cần thuê máy chủ ảo ($5/tháng) và không cần lo chuyện bảo mật server.

## Luồng hoạt động (Workflow)
Quy trình "Trí tuệ nhân tạo làm ca đêm" diễn ra như sau:

1. **Ban ngày (Trạng thái Offline):** 
   - Bạn làm việc trên Obsidian, kéo thả file PDF, viết note nháp vào `raw/`.
   - Cuối ngày, hệ thống (thông qua plugin *Obsidian Git*) tự động `git push` Vault của bạn lên một Private Repo trên GitHub để sao lưu. Sau đó bạn tắt máy đi ngủ.

2. **Nửa đêm (Cloud Cronjob):**
   - GitHub Actions được kích hoạt tự động lúc 2:00 sáng.
   - Nó checkout Vault của bạn vào một máy ảo Ubuntu miễn phí của GitHub.
   - Nó chạy script Python / [[Hermes Agent]] kết nối với **Gemini API**.
   - AI dọn dẹp link gãy, tổng hợp các bài báo bạn mới nạp, sinh ra Flashcard, và tạo ra các trang `Insight.md` mới.

3. **Ghi lại kết quả (Write-back):**
   - Sau khi suy nghĩ xong, GitHub Actions tự động `git commit` và `git push` các trang Markdown mới sinh ra ngược trở lại Repo.

4. **Sáng hôm sau:**
   - Bạn bật máy lên, Obsidian Git tự động `git pull`.
   - Bạn nhận được một bản báo cáo tinh tươm và các trang Wiki mới tinh do AI tự viết trong lúc bạn đang ngủ.

## Yêu cầu bảo mật
- **Private Repo:** Bắt buộc phải để Vault ở chế độ Private Repo để bảo vệ dữ liệu cá nhân.
- **GitHub Secrets:** Tuyệt đối không hardcode API Key. Phải lưu Gemini API Key vào GitHub Repository Secrets (`Settings > Secrets and variables > Actions`).

Giải pháp này kết hợp hoàn hảo với **Gemini API Free Tier**, tạo ra một vòng lặp in tiền và sinh tri thức **vĩnh viễn tự động với giá $0**.