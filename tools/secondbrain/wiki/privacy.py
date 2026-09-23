"""Privacy guardrail: phát hiện note nhạy cảm (đường dẫn, nhãn, secret/số thẻ trong nội dung)."""

from __future__ import annotations

import re

from ..vault_io import Note

# Secret/PII precision-first: chỉ khớp định dạng NHẬN DIỆN CHẮC (private key, token nhà cung cấp,
# hoặc gán `key: <giá-trị-dài-không-cách>`) → err an-toàn (loại note khỏi cloud) mà ít oan cho prose
# chỉ NHẮC "api key". Note vẫn đọc/ingest được local; chỉ chặn gửi LLM cloud.
_SECRET_PATTERNS = [
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),                 # khối private key
    re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),                          # Google API key
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),                             # OpenAI-style
    re.compile(r"\bgh[posru]_[A-Za-z0-9]{30,}\b"),                      # GitHub token
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),                               # AWS access key
    re.compile(r"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b"),                  # Slack token
]
# gán `key: <giá-trị-dài>` — giá trị (group "v") còn phải qua `_real_assigned_value`
_ASSIGNED_SECRET = re.compile(r"(?i)\b(?P<k>api[_-]?key|secret|password|passwd|token)\b\s*[:=]\s*"
                              r"['\"]?(?P<v>[A-Za-z0-9/+_\-]{12,})")

# Giá trị MẪU trong README/tài liệu (tin radar chép README repo): `your-api-key`, `YOUR_GROQ_KEY`,
# `dapi-xxxxxxxx`, `replace-with-a-strong-password`… — không phải secret, loại để khỏi oan.
_PLACEHOLDER = re.compile(r"(?i)your|xxxx|example|replace|change|placeholder|dummy|sample")
_ENV_NAME = re.compile(r"[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+")   # ROBOFLOW_API_KEY = tên biến env


def _sequential_run(s: str, n: int = 6) -> bool:
    """Có dãy ≥n ký tự liên tiếp tăng dần (`abcdef`, `123456`) — dấu hiệu token VÍ DỤ bịa tay
    (`ghp_aBcDeFgH…`, `AKIA1234567890…`); token thật ngẫu nhiên gần như không có (~62⁻⁵/vị trí)."""
    s, run = s.casefold(), 1
    for a, b in zip(s, s[1:], strict=False):
        run = run + 1 if ord(b) == ord(a) + 1 else 1
        if run >= n:
            return True
    return False


def _fake_token(tok: str) -> bool:
    return bool(_PLACEHOLDER.search(tok)) or _sequential_run(tok)


def _real_assigned_value(key: str, val: str) -> bool:
    """Giá trị gán cho key có giống secret thật? Loại: chữ mẫu, tên biến env, giá trị chỉ nhắc lại
    tên key (`admin_password`), và chuỗi chữ-thường thuần ngắn (`openai-oauth`) — secret thật thường
    có số / hoa-thường lẫn lộn / dài."""
    if _fake_token(val) or _ENV_NAME.fullmatch(val):
        return False
    if re.sub(r"[_-]", "", key).casefold() in re.sub(r"[_-]", "", val).casefold():
        return False
    mixed_case = val.lower() != val and val.upper() != val
    return any(c.isdigit() for c in val) or mixed_case or len(val) >= 20


# PII số thẻ tín dụng/ghi nợ (khoảng trống đã ghi ở diem-yeu §10). Ứng viên = 13–19 chữ số nhóm
# tùy chọn bằng cách/gạch; CHỈ báo khi khớp TIỀN TỐ thẻ thật + qua Luhn checksum → gần 0 oan (số
# ngẫu nhiên qua cả prefix lẫn Luhn cực hiếm; hash/ID trong vault thường có chữ nên không lọt).
# CHỈ nhận 2 hình dạng thẻ THẬT: 13–19 chữ số LIỀN, hoặc nhóm 4-4-4-4 (space/gạch). KHÔNG nhận
# dãy số cách-nhau tùy ý (mảng dữ liệu 3-số/nhóm) — đó là nguồn oan trên KB lớn. biên (?<![\w.])
# chặn dãy DÍNH chữ/định-danh (DOI 'd41586-023-…', ID trong URL). → 0 oan đo trên vault + radar.
_CARD_CANDIDATE = re.compile(
    r"(?<![\w.])(?:\d{13,19}|\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4})(?![\w.])"
)


# Tiền tố thẻ thật + ĐỘ DÀI hợp lệ của từng mạng (Visa/Mastercard/Amex/Discover/JCB/UnionPay).
# Chỉ tiền tố thì oan: SĐT mẫu '5511999999999' (13 số, đầu 55) qua cả Luhn — nhưng Mastercard
# luôn 16 số.
_CARD_NETWORKS = [
    (re.compile(r"4"), {13, 16, 19}),
    (re.compile(r"5[1-5]"), {16}),
    (re.compile(r"3[47]"), {15}),
    (re.compile(r"6011|65|35\d\d|62"), set(range(16, 20))),
]


def _card_network_ok(digits: str) -> bool:
    return any(p.match(digits) and len(digits) in lens for p, lens in _CARD_NETWORKS)


def _luhn_ok(num: str) -> bool:
    """Luhn checksum (mod-10) — chuẩn xác thực số thẻ. `num` = chuỗi CHỈ chữ số."""
    total, alt = 0, False
    for ch in reversed(num):
        d = ord(ch) - 48
        if alt:
            d = d * 2 - 9 if d * 2 > 9 else d * 2
        total += d
        alt = not alt
    return total % 10 == 0


# PII MỀM VN — số điện thoại + CCCD/CMND (diem-yeu §10 từng xếp là "chưa phủ vì dễ oan": số ĐT/ID
# KHÔNG có checksum như thẻ, nên bắt theo hình dạng là báo oan hàng loạt). Đo thật trên 16.660 note
# (vault + radar-vault): chỉ theo hình dạng → 6 note dính và CẢ 6 ĐỀU OAN (ISBN 10 số của sách
# RISC-V, đoạn hash `050899334244`, số mẫu `0987654321` trong tài liệu yt-dlp, dãy `081024 1312`
# trong bảng số liệu paper). Vì vậy dùng CỔNG NGỮ CẢNH như hệ DLP thật: chỉ tính khi NGAY TRƯỚC số
# có từ khoá khai báo (SĐT/điện thoại/zalo/CCCD/CMND/MST…). Đo lại: 0 oan trên 16.660 note, vẫn bắt
# đủ 6/6 ca thật (kể cả `0912 345 678`, `090.123.4567`, `+84912345678`).
# Cue viết bằng CÁC BIẾN THỂ CỤ THỂ (có dấu / không dấu) chứ không dùng char-class chéo: nhờ vậy
# cổng rẻ bên dưới có thể liệt kê đúng những chuỗi con BẮT BUỘC, thay vì mốc quá rộng như "a s".
_PII_CUE = (
    r"(?:s[ốo]\s*)?(?:sđt|sdt|đt|dt|phone|tel|mobile|hotline|zalo|điện\s*thoại|dien\s*thoai|"
    r"cccd|cmnd|căn\s*cước|can\s*cuoc|chứng\s*minh|chung\s*minh|mst)"
)
_PII_SEP = r"[.\s-]?"
_SOFT_PII = re.compile(
    rf"{_PII_CUE}[^\n\d]{{0,12}}(?:"
    rf"(?:\+?84|0)(?:3[2-9]|5[2689]|7[06-9]|8[1-9]|9\d)(?:{_PII_SEP}\d){{7}}"   # SĐT di động VN
    rf"|0(?:0[1-9]|[1-8]\d|9[0-6])(?:{_PII_SEP}\d){{9}}"                     # CCCD 12 số, mã tỉnh
    rf")(?!\d)",
    re.I,
)


# Cổng RẺ: chuỗi con bắt buộc phải có nếu `_SOFT_PII` khớp (SIÊU TẬP của phần cue, cả bản có dấu
# lẫn không dấu). `in` trên str là memchr ở tầng C, còn `_SOFT_PII` có lượng tử lồng
# `(?:[.\s-]?\d){7}` nên backtracking đắt. Đo: 202ms → 4ms cho 1 lượt quét 445 trang, và
# `query_context` gọi `is_sensitive_note` cho MỌI trang MỖI query nên khoản này vào thẳng p50.
_PII_CUE_HINTS = (
    "sđt", "sdt", "đt", "dt", "phone", "tel", "mobile", "hotline", "zalo",
    "thoại", "thoai", "cccd", "cmnd", "cước", "cuoc", "chứng minh", "chung minh", "mst",
)


def _has_soft_pii(text: str) -> bool:
    """text chứa SĐT/CCCD VN ĐƯỢC KHAI BÁO bằng từ khoá ngữ cảnh — precision-first (0 oan đã đo).

    Chi phí tỷ lệ với SỐ LẦN XUẤT HIỆN mốc, không theo độ dài trang: `str.find` (memchr, tầng C)
    định vị mốc rồi chỉ chạy regex trên CỬA SỔ quanh đó. Trước đây quét regex cả thân trang tốn
    202ms/445 trang, mà `is_sensitive_note` được gọi cho MỌI trang MỖI query.
    """
    low = text.lower()
    for hint in _PII_CUE_HINTS:
        at = low.find(hint)
        while at != -1:
            # lùi 12 ký tự vì mốc có thể nằm GIỮA cue ('thoại' trong 'điện thoại') mà regex đòi
            # khớp cả cue; tiến 60 ký tự đủ cho cue + ≤12 ký tự đệm + số dài nhất có dấu phân cách.
            if _SOFT_PII.search(text[max(0, at - 12):at + 60]):
                return True
            at = low.find(hint, at + 1)
    return False


def _has_card_number(text: str) -> bool:
    """True nếu text chứa số thẻ HỢP LỆ (tiền tố thẻ thật + Luhn) — precision-first, ít oan."""
    for m in _CARD_CANDIDATE.finditer(text):
        digits = m.group().replace(" ", "").replace("-", "")
        if _card_network_ok(digits) and _luhn_ok(digits):
            return True
    return False


def _has_secret_content(text: str) -> bool:
    """text chứa secret/khoá/PII NHẬN DIỆN CHẮC (thẻ + SĐT/CCCD có khai báo); precision-first."""
    if any(not _fake_token(m.group()) for p in _SECRET_PATTERNS for m in p.finditer(text)):
        return True
    if any(_real_assigned_value(m["k"], m["v"]) for m in _ASSIGNED_SECRET.finditer(text)):
        return True
    return _has_card_number(text) or _has_soft_pii(text)


_SENSITIVE_CACHE: dict[tuple[str, int, int], bool] = {}   # (path, mtime_ns, size) → kết luận


def _cached_secret_content(note: Note) -> bool:
    """`_has_secret_content` có cache theo (đường dẫn, mtime, kích thước) của note.

    `query_context` gọi `is_sensitive_note` cho MỌI trang MỖI query → quét secret 445 thân trang
    mỗi câu, đo được 288ms/câu. Sửa note ⇒ mtime/size đổi ⇒ tự quét lại (không có cửa sổ mù).
    """
    try:
        st = note.path.stat()
        key = (str(note.path), st.st_mtime_ns, st.st_size)
    except OSError:
        return _has_secret_content(note.body)     # note trong bộ nhớ (test/tmp) → tính trực tiếp
    if key not in _SENSITIVE_CACHE:
        if len(_SENSITIVE_CACHE) > 20_000:
            _SENSITIVE_CACHE.clear()
        _SENSITIVE_CACHE[key] = _has_secret_content(note.body)
    return _SENSITIVE_CACHE[key]


def is_sensitive_note(note: Note) -> bool:
    """True nếu note phải bị loại khỏi context agent/cloud LLM theo privacy guardrail.

    Ba tầng: (1) đường dẫn (`secret/`…), (2) frontmatter (tags/classification), (3) QUÉT NỘI DUNG
    tìm secret/khoá (bắt cả note nhạy cảm QUÊN gắn nhãn → chống lọt lên cloud LLM).
    """
    markers = {
        "classification/confidential", "confidential", "sensitive", "secret",
        "_sensitive", "secrets",
    }
    # chỉ THƯ MỤC: tên file là tiêu đề tin/note ("Even the Secret Service…") → không phải nhãn
    parts = {p.lower() for p in note.path.parent.parts}
    if parts & markers or any(m in part for part in parts for m in ("_sensitive", "secret")):
        return True
    vals: list[str] = []
    for key in ("tags", "tag", "classification", "privacy", "sensitivity"):
        v = note.meta.get(key)
        if isinstance(v, (list, tuple, set)):
            vals.extend(str(x).strip().lower() for x in v)
        elif v:
            vals.append(str(v).strip().lower())
    if any(v in markers or v.startswith("classification/confidential") for v in vals):
        return True
    return _cached_secret_content(note)
