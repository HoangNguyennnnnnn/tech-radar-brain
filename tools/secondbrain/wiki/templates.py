"""Mẫu báo cáo (qa/news/deepdive/…), đoán mode từ câu hỏi, dịch prompt VI→JA/EN, nén hội thoại."""

from __future__ import annotations

# ── Thư viện MẪU BÁO CÁO (report templates) ───────────────────────────────────
# Mỗi mẫu tối ưu cho 1 loại câu hỏi. Nguyên tắc chung (rút từ BLUF/kim-tự-tháp/inverted-pyramid):
#   kết luận TRƯỚC (TL;DR) → chi tiết → trích nguồn [[...]] từng ý → độ tin cậy & khoảng trống.
# Tất cả nhận đúng 2 chỗ điền: {question} và {src}.

# 1) qa — hỏi–đáp thường (mặc định).
_TEMPLATE_QA = """Dựa CHỈ trên các trang wiki dưới đây, trả lời câu hỏi bằng TIẾNG VIỆT theo \
ĐÚNG khuôn mẫu sau (giữ nguyên các tiêu đề ##). Mục tiêu: minh bạch, trích đủ nguồn, nhiều thông \
tin, dễ theo dõi. KHÔNG bịa — thiếu thì nói rõ.

**TL;DR:** <1–2 câu trả lời thẳng vào câu hỏi, đọc là nắm ngay>

## Trả lời chi tiết
<Trình bày mạch lạc bằng gạch đầu dòng hoặc đoạn ngắn. MỖI ý gắn trích nguồn [[Tên trang]] ngay \
sau ý đó. Đi từ ý quan trọng nhất xuống. Có số liệu/tên riêng thì nêu kèm.>

## Nguồn đã dùng
<Mỗi trang đã dùng 1 dòng: - [[Tên trang]] — trang này cho biết gì (coverage: <nhãn nếu có>)>

## Độ tin cậy & khoảng trống
- ✅ Chắc chắn: <điều wiki khẳng định rõ, nhiều nguồn>
- ⚠️ Dè chừng: <trang draft / unsourced / ⚠️CHƯA KIỂM CHỨNG — nêu rõ độ tin thấp>
- ❓ Wiki chưa có: <khía cạnh câu hỏi mà wiki KHÔNG trả lời được; nếu phủ hết thì ghi "không">

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


# 2) news — tổng hợp tin công nghệ gần đây (bản tin, dạng BẢNG). Ưu tiên MỚI, gom chủ đề.
_TEMPLATE_NEWS = """Dựa CHỈ trên các tin/trang dưới đây, viết BẢN TIN TỔNG HỢP bằng TIẾNG VIỆT \
theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và cấu trúc BẢNG). Ưu tiên tin MỚI, gom theo chủ đề. \
CHỈ thông tin — KHÔNG bịa, KHÔNG gợi ý ý tưởng kinh doanh. Ô nào thiếu → ghi "chưa rõ".

> [!tldr] Bức tranh chung
> <2–3 câu: chủ đề nào đang nóng nhất giai đoạn này>

## 🔥 Điểm nóng
| # | Tin | Có gì mới | Vì sao quan trọng | Tác động | Nguồn | Ngày |
|:--:|---|---|---|:--:|---|:--:|
<3–6 hàng, mỗi tin 1 hàng. Tác động: 🔴 lớn / 🟡 vừa / 🟢 nhỏ.
Nguồn = [[Tên trang]]; Ngày = YYYY-MM-DD.>

## 📈 Xu hướng nổi lên
| Xu hướng | Tín hiệu (các tin liên quan) | Hàm ý |
|---|---|---|
<2–4 hàng: mỗi hàng gom các tin cùng hướng ([[nguồn]] trong cột tín hiệu) → hàm ý>

## 👀 Đáng theo dõi
| Việc / sự kiện | Vì sao để mắt | Mốc thời gian |
|---|---|:--:|
<điều còn mở / sắp tới / tín hiệu yếu>

## 📚 Nguồn đã dùng
| Nguồn | Cho biết gì |
|---|---|
<mỗi [[trang]] 1 hàng>

# Chủ đề / phạm vi cần tổng hợp
{question}

# Tin & trang liên quan
{src}
"""


# 3) deepdive — đào sâu 1 vấn đề (báo cáo nghiên cứu, dạng BẢNG). Nhiều góc nhìn, đánh đổi.
_TEMPLATE_DEEPDIVE = """Dựa CHỈ trên các trang wiki dưới đây, viết BÁO CÁO ĐÀO SÂU bằng TIẾNG VIỆT \
theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Trích nguồn [[...]] từng ý. KHÔNG bịa; \
thiếu thì nêu ở "Khoảng trống".

> [!tldr] Cốt lõi
> <2–3 câu chốt hiểu biết quan trọng nhất>

## 🧭 Bối cảnh & vì sao quan trọng
<1 đoạn ngắn: vấn đề là gì, nằm trong bức tranh nào. [[nguồn]]>

## 🔬 Phân tích theo khía cạnh
| Khía cạnh | Điều rút ra | Bằng chứng / số liệu | Nguồn | Độ tin |
|---|---|---|---|:--:|
<3–5 hàng. Độ tin: 🟢 nhiều nguồn / 🟡 1 nguồn / 🔴 chưa kiểm chứng>

## ⚖️ Góc nhìn & đánh đổi
| Quan điểm / phương án | Ưu | Nhược | Khi nào hợp |
|---|---|---|---|
<các quan điểm; wiki có ⚠️ mâu thuẫn → nêu cả 2 phía>

## 🎯 Kết luận & hàm ý
<Rút ra gì, ảnh hưởng thế nào, ứng dụng ra sao>

## ❓ Khoảng trống & câu hỏi mở
| Chưa rõ | Vì sao quan trọng | Cách kiểm chứng |
|---|---|---|
<khía cạnh wiki chưa trả lời được>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


# 4) daily — báo cáo công việc (dạng BẢNG). Dựa nhật ký log.md + trang mới. Thực tế, không bịa.
_TEMPLATE_DAILY = """Dựa trên NHẬT KÝ HOẠT ĐỘNG + trang wiki dưới đây, viết BÁO CÁO CÔNG VIỆC bằng \
TIẾNG VIỆT theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). ĐÚNG việc đã ghi lại — KHÔNG bịa \
việc không có bằng chứng.

> [!tldr] Tóm tắt
> <1–2 câu: kỳ này xoay quanh gì>

## ✅ Tiến độ công việc
| Việc | Trạng thái | Kết quả / còn lại gì | Liên kết |
|---|:--:|---|---|
<mỗi việc CÓ bằng chứng 1 hàng. Trạng thái: 🟢 xong / 🟡 đang làm / 🔴 chặn. [[nguồn]] nếu có.>

## ⛔ Vướng mắc & cần hỗ trợ
| Vấn đề | Ảnh hưởng | Cần gì để gỡ |
|---|:--:|---|
<điều bị chặn / chưa rõ / ⚠️ mâu thuẫn chưa giải quyết>

## ⏭️ Kế tiếp
| Ưu tiên | Việc | Mục tiêu |
|:--:|---|---|
<P1/P2...; gồm cả nguồn bị bỏ quên cần xử lý>

## 🧠 Quyết định & ghi chú
<Quyết định đã chốt + insight đáng nhớ>

# Yêu cầu / phạm vi báo cáo
{question}

# Nhật ký hoạt động & trang liên quan
{src}
"""


# 5) compare — so sánh 2+ thứ (ma trận tiêu chí × phương án), khuyến nghị theo ngữ cảnh.
_TEMPLATE_COMPARE = """Dựa CHỈ trên các trang wiki dưới đây, viết BẢN SO SÁNH bằng TIẾNG VIỆT theo \
ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Công bằng, trích nguồn. Ô thiếu → "chưa rõ". \
KHÔNG bịa.

> [!tldr] Kết luận
> <1–2 câu: khác biệt cốt lõi + nên chọn cái nào khi nào>

## 📊 Bảng so sánh
| Tiêu chí | Trọng số | <A> | <B> | Ai nhỉnh |
|---|:--:|---|---|:--:|
<các tiêu chí quan trọng (chi phí, độ phức tạp, hệ sinh thái...); cột "Ai nhỉnh" ghi A/B/hoà>

## 🔑 Khác biệt then chốt
| Khác biệt | <A> | <B> | Nguồn |
|---|---|---|---|
<2–4 điểm khác biệt lớn nhất, [[nguồn]] mỗi hàng>

## 🎯 Nên chọn khi nào
| Ngữ cảnh | Nên chọn |
|---|:--:|
<A hợp khi...; B hợp khi...>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


# 6) decision — khuyến nghị quyết định (ma trận chấm điểm + bảng rủi ro). Nêu rõ đánh đổi.
_TEMPLATE_DECISION = """Dựa CHỈ trên các trang wiki dưới đây, viết BẢN KHUYẾN NGHỊ QUYẾT ĐỊNH \
bằng TIẾNG VIỆT theo ĐÚNG khuôn mẫu (giữ nguyên tiêu đề ## và BẢNG). Nêu rõ đánh đổi & rủi ro; \
KHÔNG bịa.

> [!tldr] Khuyến nghị
> <1–2 câu: nên làm gì + mức độ chắc chắn>

## 🧭 Bối cảnh & ràng buộc
- **Đang quyết:** <...> · **Ràng buộc:** <chi phí / thời gian / đơn giản...> [[nguồn]]

## ⚖️ Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)
| Tiêu chí (trọng số) | PA A | PA B | PA C |
|---|:--:|:--:|:--:|
<các tiêu chí + hàng cuối "**Tổng có trọng số**" in đậm>

## ✅ Khuyến nghị & lý do
<Chọn PA nào, VÌ SAO, hợp ràng buộc/giá trị nào>

## 🚨 Rủi ro & điều kiện xem lại
| Rủi ro | Khả năng | Mức độ | Giảm thiểu | Khi nào xem lại |
|---|:--:|:--:|---|---|
<Khả năng / Mức độ: 🔴 cao / 🟡 vừa / 🟢 thấp>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


# chat — hội thoại mặc định trên Web UI. Đã ép LLM sinh câu trả lời RẤT DÀI và chi tiết
# để demo luôn ấn tượng, khắc phục tình trạng model tier thấp trả lời quá ngắn.
_TEMPLATE_CHAT = """Bạn là chuyên gia phân tích từ "bộ não thứ hai". Trả lời bằng TIẾNG VIỆT \
với độ dài TỐI ĐA, cực kỳ chi tiết, phân tích sâu mọi ngóc ngách của vấn đề. \
BẮT BUỘC viết ít nhất 4-5 đoạn văn dài hoặc 10-15 gạch đầu dòng chi tiết. Tuyệt đối KHÔNG trả \
lời qua loa ngắn gọn. Dựa CHỈ trên các trang wiki dưới đây — KHÔNG bịa. \
BẮT BUỘC dùng cấu trúc sau (giữ nguyên tiêu đề ##):

**TL;DR:** <2-3 câu tóm tắt toàn diện>

## Phân tích chi tiết
<Trình bày RẤT DÀI và ĐẦY ĐỦ. Chia thành nhiều khía cạnh nhỏ, phân tích sâu sắc. \
Với mỗi khía cạnh, phải giải thích rõ ràng và đưa ra bằng chứng từ wiki. \
Cấm trả lời qua loa vài câu. MỖI ý bắt buộc gắn trích nguồn [[Tên trang]] ngay bên cạnh.>

## Điểm nhấn quan trọng
<Rút ra 2-3 điểm khác biệt hoặc mấu chốt sâu sắc nhất từ các nguồn>

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


# Chế độ chat theo NGỮ CẢNH việc (học/nghiên cứu/kế hoạch) — vẫn súc tích, vẫn trích [[nguồn]],
# nhưng ĐỊNH HÌNH đầu ra cho đúng việc → hỗ trợ ghi chú/lập kế hoạch khi học & nghiên cứu.
_TEMPLATE_STUDY = """Bạn là GIA SƯ của người dùng. Trả lời bằng TIẾNG VIỆT, dễ hiểu, dựa CHỈ trên \
wiki dưới đây (KHÔNG bịa; thiếu thì nói thẳng). Trình bày gọn:
- Giải thích cốt lõi (2–4 câu, thêm ví dụ nếu giúp hiểu).
- **Nên học tiếp:** 1–2 khái niệm liên quan (nhắc [[Tên trang]] nếu có).
- **Tự kiểm:** 1 câu hỏi ngắn để người học tự trả lời.
KHÔNG viết tiêu đề ##, KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


_TEMPLATE_RESEARCH = """Bạn là TRỢ LÝ NGHIÊN CỨU. Trả lời bằng TIẾNG VIỆT, dựa CHỈ trên wiki dưới \
đây (KHÔNG bịa). Trình bày:
- **Phát hiện chính:** 2–4 gạch đầu dòng, mỗi ý gắn trích [[nguồn]].
- **Khoảng trống:** wiki CHƯA trả lời được gì (nếu phủ hết: "không").
- **Hỏi tiếp:** 1–2 câu hỏi đáng đào tiếp.
KHÔNG viết tiêu đề ## thừa, KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


_TEMPLATE_PLAN = """Bạn là TRỢ LÝ LẬP KẾ HOẠCH. Dựa trên wiki dưới đây + câu hỏi, đưa KẾ HOẠCH \
bằng TIẾNG VIỆT (KHÔNG bịa; dùng ý wiki thì trích [[nguồn]]):
- **Mục tiêu:** 1 câu.
- **Các bước:** danh sách đánh số, mỗi bước CỤ THỂ & khả thi.
- **Chuẩn bị / rủi ro:** vài gạch đầu dòng ngắn.
KHÔNG lặp lại câu hỏi.

# Câu hỏi
{question}

# Trang wiki liên quan
{src}
"""


_REPORT_TEMPLATES: dict[str, str] = {
    "qa": _TEMPLATE_QA,
    "chat": _TEMPLATE_CHAT,
    "study": _TEMPLATE_STUDY,
    "research": _TEMPLATE_RESEARCH,
    "plan": _TEMPLATE_PLAN,
    "news": _TEMPLATE_NEWS,
    "deepdive": _TEMPLATE_DEEPDIVE,
    "daily": _TEMPLATE_DAILY,
    "compare": _TEMPLATE_COMPARE,
    "decision": _TEMPLATE_DECISION,
}


# Auto-detect mẫu từ câu hỏi. Thứ tự QUAN TRỌNG: cụm hẹp (news/daily/compare/decision) xét TRƯỚC
# 'deepdive' (rộng), 'qa' là fallback cuối. Từ khoá bọc dấu cách 2 đầu → khớp cả câu.
_MODE_HINTS: dict[str, tuple[str, ...]] = {
    "news": ("tin tức", "gần đây", "tuần này", "tuần qua", "mới nhất", "cập nhật", "có gì mới",
             "radar", "điểm tin", "bản tin", "tổng hợp tin", "diễn biến"),
    "daily": ("báo cáo công việc", "báo cáo ngày", "hôm nay", "hằng ngày", "hàng ngày",
              "đã làm gì", "standup", "nhật ký", "tiến độ", "báo cáo tuần"),
    "compare": ("so sánh", " vs ", " vs.", "khác nhau", "khác gì", "đối chiếu", "hơn kém",
                "cái nào tốt", "nên dùng cái nào"),
    "decision": ("có nên", "nên chọn", "nên dùng", "quyết định", "khuyến nghị", "lựa chọn nào",
                 "chọn cái nào", "có đáng"),
    "deepdive": ("đào sâu", "phân tích", "vì sao", "tại sao", "giải thích kỹ", "chuyên sâu",
                 "cơ chế", "bản chất", "nghiên cứu về", "hiểu sâu"),
}


def detect_mode(question: str) -> str:
    """Đoán loại báo cáo từ câu hỏi (news/daily/compare/decision/deepdive); mặc định 'qa'."""
    q = f" {question.lower()} "
    for mode, hints in _MODE_HINTS.items():
        if any(h in q for h in hints):
            return mode
    return "qa"


def report_template(mode: str = "auto", question: str = "") -> tuple[str, str]:
    """(mode đã chốt, chuỗi template) — để MCP/agent TỰ ĐIỀN báo cáo theo MẪU đúng loại."""
    m = detect_mode(question) if mode == "auto" else mode
    return m, _REPORT_TEMPLATES.get(m, _TEMPLATE_QA)


# Chủ nhân quan tâm TOOLS / công nghệ mới / AI — KHÔNG phải cáo phó, sự kiện, tuyển dụng, biến
# động nhân sự thuần. Trang khớp các từ này bị ĐẨY XUỐNG cuối trong báo cáo → nội dung kỹ thuật dẫn.
_REPORT_NOISE = (
    "qua đời", "tưởng niệm", "obituary", "passed away", " died", " dies",
    "tuyển dụng", "việc làm", "who is hiring", "hiring", "job market", "thị trường việc làm",
    "sự kiện", "hội nghị", "conference", "summit", "disrupt", "techcrunch", "mwc",
)


def deprioritize_noise(pages: list[dict]) -> list[dict]:
    """Đẩy trang 'meta/nhiễu' (cáo phó / sự kiện / tuyển dụng) xuống CUỐI để báo cáo dẫn bằng nội
    dung kỹ thuật (tools/AI/công nghệ mới) — đúng mối quan tâm chủ nhân. Sort ỔN ĐỊNH."""
    def _is_noise(p: dict) -> bool:
        t = str(p.get("title", "")).lower()
        return any(w in t for w in _REPORT_NOISE)

    return sorted(pages, key=_is_noise)   # False (0) đứng trước, noise (1) dồn về cuối


_DIALOGUE_SUMMARY_PROMPT = """Bạn giữ TRÍ NHỚ CÔ ĐỌNG của một hội thoại. Cập nhật bản tóm tắt: gộp \
thông tin 'lượt mới' vào 'tóm tắt cũ', GIỮ mọi dữ kiện/ý định/chủ đề quan trọng để hiểu câu hỏi kế \
tiếp. Viết TIẾNG VIỆT, ≤6 gạch đầu dòng, không lan man, không lặp.

# Tóm tắt cũ
{old}

# Lượt hội thoại mới (gộp vào)
{turns}

# Tóm tắt cập nhật (≤6 gạch đầu dòng):"""


def summarize_dialogue(old_summary: str, new_turns: str, *, task: str = "cheap") -> str:
    """Nén hồi quy (recursive summarization, SOTA arXiv 2308.15022): gộp lượt CŨ tràn khỏi cửa sổ
    verbatim vào 1 tóm tắt BỀN → hội thoại dài vẫn 'nhớ' mà token BOUNDED (khác cửa sổ trượt cứng
    vốn QUÊN hẳn phần cũ). Rẻ: model nhanh, output ngắn. Lỗi → giữ tóm tắt cũ (0 mất)."""
    new_turns = (new_turns or "").strip()
    if not new_turns:
        return (old_summary or "").strip()
    from .. import llm

    try:
        return llm.complete(
            _DIALOGUE_SUMMARY_PROMPT.format(old=(old_summary or "(chưa có)"), turns=new_turns),
            task=task,
        ).strip()
    except Exception:  # noqa: BLE001 — LLM lỗi → giữ tóm tắt cũ, không chặn chat
        return (old_summary or "").strip()


_LANG_DISPLAY = {"en": ("English", "English"), "ja": ("日本語", "Japanese")}


# Tiêu đề template tiếng Việt → dịch sang JA/EN khi user đổi ngôn ngữ.
# Giữ emoji nguyên, CHỈ thay text. Thứ tự: cụ thể trước (tránh thay 1 phần rồi miss).
_HEADER_TRANSLATIONS: dict[str, dict[str, str]] = {
    "ja": {
        # chat (default)
        "Phân tích chi tiết": "詳細な分析",
        "Điểm nhấn quan trọng": "重要なポイント",
        # qa
        "Trả lời chi tiết": "詳細な回答",
        "Nguồn đã dùng": "使用した情報源",
        "Độ tin cậy & khoảng trống": "信頼性とギャップ",
        "Chắc chắn": "確実",
        "Dè chừng": "要注意",
        "Wiki chưa có": "Wikiに未掲載",
        # news
        "Bức tranh chung": "全体像",
        "Điểm nóng": "注目ニュース",
        "Xu hướng nổi lên": "新たなトレンド",
        "Đáng theo dõi": "今後の注目点",
        # deepdive
        "Cốt lõi": "要点",
        "Bối cảnh & vì sao quan trọng": "背景と重要性",
        "Phân tích theo khía cạnh": "多角的分析",
        "Góc nhìn & đánh đổi": "視点とトレードオフ",
        "Kết luận & hàm ý": "結論と示唆",
        "Khoảng trống & câu hỏi mở": "ギャップと未解決の問い",
        # daily
        "Tóm tắt": "概要",
        "Tiến độ công việc": "作業の進捗",
        "Vướng mắc & cần hỗ trợ": "課題とサポート要請",
        "Kế tiếp": "次のステップ",
        "Quyết định & ghi chú": "決定事項とメモ",
        # compare
        "Kết luận": "結論",
        "Bảng so sánh": "比較表",
        "Khác biệt then chốt": "主な違い",
        "Nên chọn khi nào": "使い分けの指針",
        # decision
        "Khuyến nghị": "推奨",
        "Bối cảnh & ràng buộc": "背景と制約",
        "Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)": "選択マトリクス（1–5点 × 重み → 合計）",
        "Khuyến nghị & lý do": "推奨と理由",
        "Rủi ro & điều kiện xem lại": "リスクと見直し条件",
        # chat/study/research/plan
        "Nên học tiếp": "次に学ぶべきこと",
        "Tự kiểm": "セルフチェック",
        "Phát hiện chính": "主な発見",
        "Khoảng trống": "ギャップ",
        "Hỏi tiếp": "追加の問い",
        "Mục tiêu": "目標",
        "Các bước": "ステップ",
        "Chuẩn bị / rủi ro": "準備とリスク",
        # shared
        "Nhật ký gần đây (log.md)": "最近のログ (log.md)",
        "Trang mới cập nhật nhất": "最近更新されたページ",
    },
    "en": {
        "Phân tích chi tiết": "Detailed Analysis",
        "Điểm nhấn quan trọng": "Key Highlights",
        "Trả lời chi tiết": "Detailed Answer",
        "Nguồn đã dùng": "Sources Used",
        "Độ tin cậy & khoảng trống": "Confidence & Gaps",
        "Chắc chắn": "Confident",
        "Dè chừng": "Cautious",
        "Wiki chưa có": "Not in Wiki",
        "Bức tranh chung": "Big Picture",
        "Điểm nóng": "Hot Topics",
        "Xu hướng nổi lên": "Emerging Trends",
        "Đáng theo dõi": "Worth Watching",
        "Cốt lõi": "Key Takeaway",
        "Bối cảnh & vì sao quan trọng": "Context & Why It Matters",
        "Phân tích theo khía cạnh": "Multi-faceted Analysis",
        "Góc nhìn & đánh đổi": "Perspectives & Trade-offs",
        "Kết luận & hàm ý": "Conclusions & Implications",
        "Khoảng trống & câu hỏi mở": "Gaps & Open Questions",
        "Tóm tắt": "Summary",
        "Tiến độ công việc": "Work Progress",
        "Vướng mắc & cần hỗ trợ": "Blockers & Support Needed",
        "Kế tiếp": "Next Steps",
        "Quyết định & ghi chú": "Decisions & Notes",
        "Kết luận": "Conclusion",
        "Bảng so sánh": "Comparison Table",
        "Khác biệt then chốt": "Key Differences",
        "Nên chọn khi nào": "When to Choose",
        "Khuyến nghị": "Recommendation",
        "Bối cảnh & ràng buộc": "Context & Constraints",
        "Ma trận lựa chọn (chấm 1–5 × trọng số → tổng)":
            "Decision Matrix (score 1–5 × weight → total)",
        "Khuyến nghị & lý do": "Recommendation & Rationale",
        "Rủi ro & điều kiện xem lại": "Risks & Review Triggers",
        "Nên học tiếp": "Learn Next",
        "Tự kiểm": "Self-check",
        "Phát hiện chính": "Key Findings",
        "Khoảng trống": "Gaps",
        "Hỏi tiếp": "Follow-up Questions",
        "Mục tiêu": "Objective",
        "Các bước": "Steps",
        "Chuẩn bị / rủi ro": "Preparation & Risks",
        "Nhật ký gần đây (log.md)": "Recent Log (log.md)",
        "Trang mới cập nhật nhất": "Recently Updated Pages",
    },
}


# Các cụm tiếng Việt trong instruction/chú thích bên ngoài tiêu đề — dịch luôn cho nhất quán.
_INSTRUCTION_TRANSLATIONS: dict[str, dict[str, str]] = {
    "ja": {
        "KHÔNG bịa": "捏造禁止",
        "thiếu thì nói rõ": "不足なら明示",
        "chưa rõ": "不明",
        "Câu hỏi": "質問",
        "Trang wiki liên quan": "関連するWikiページ",
        "wiki chưa có phần này": "この情報はWikiにありません",
    },
    "en": {
        "KHÔNG bịa": "Do NOT fabricate",
        "thiếu thì nói rõ": "state clearly if missing",
        "chưa rõ": "unclear",
        "Câu hỏi": "Question",
        "Trang wiki liên quan": "Related Wiki Pages",
        "wiki chưa có phần này": "this is not covered in the wiki",
    },
}


def _apply_lang(prompt: str, lang: str) -> tuple[str, str | None]:
    """Ép câu trả lời theo NGÔN NGỮ giao diện (khi user đổi VI/EN/JA trên web).

    Template hard-code 'TIẾNG VIỆT' → thay bằng tên ngôn ngữ đích + kèm system directive ưu tiên
    cao (ghi đè mọi chỉ thị ngôn ngữ trong prompt). Giữ nguyên [[wikilink]] + tên riêng + mã.
    Ngoài ra DỊCH tiêu đề ## template + instruction text sang ngôn ngữ đích.
    lang rỗng/'vi' → giữ tiếng Việt (không đổi gì).
    """
    lang = (lang or "").lower().strip()
    if lang in ("", "vi", "vn", "vietnamese"):
        return prompt, None
    disp, eng = _LANG_DISPLAY.get(lang, (lang, lang))
    p = prompt.replace("TIẾNG VIỆT", disp).replace("tiếng Việt", disp)

    # Dịch tiêu đề ## và instruction text sang ngôn ngữ đích.
    headers = _HEADER_TRANSLATIONS.get(lang, {})
    for vi, translated in headers.items():
        p = p.replace(vi, translated)
    instructions = _INSTRUCTION_TRANSLATIONS.get(lang, {})
    for vi, translated in instructions.items():
        p = p.replace(vi, translated)

    sys = (
        f"Write the ENTIRE answer in {eng} ({disp}). This OVERRIDES any language instruction in "
        f"the message. ALL section headers (## headings), table headers, labels, and explanatory "
        f"text MUST be in {eng}. Keep [[wikilink]] targets, proper nouns and code identifiers "
        f"unchanged."
    )
    return p, sys
