#!/usr/bin/env python3
"""Phase 4 — Đo lường 5 chỉ số đánh giá Second Brain.

Chạy:   uv run python scripts/measure.py
         uv run sb measure
Xuất:   docs/measurement-report.md
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "tools"))

from secondbrain.measure import main

if __name__ == "__main__":
    main()
