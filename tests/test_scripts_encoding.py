"""Script PowerShell có chữ ngoài ASCII PHẢI lưu UTF-8 CÓ BOM.

Windows PowerShell 5.1 (Task Scheduler gọi `powershell.exe`) đọc file KHÔNG BOM theo bảng mã ANSI:
byte UTF-8 của chữ Việt bị hiểu thành ký tự rác, có cái trùng dấu nháy → hỏng cú pháp. Job đêm
`nightly.ps1` từng thất bại ngay dòng đầu mỗi đêm (không cả kịp ghi `nightly.log`) vì vậy.
"""

from __future__ import annotations

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def test_non_ascii_powershell_scripts_have_utf8_bom():
    bad = []
    for p in sorted(SCRIPTS.glob("*.ps1")):
        raw = p.read_bytes()
        if any(b > 127 for b in raw) and not raw.startswith(b"\xef\xbb\xbf"):
            bad.append(p.name)
    assert not bad, f"thiếu BOM UTF-8 (PowerShell 5.1 sẽ đọc sai): {bad}"
