from __future__ import annotations

from pathlib import Path
from typing import List, Any
from datetime import datetime

from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from openpyxl.utils import get_column_letter

from core.models import Video


def _fmt_date(x: Any) -> str:
    if x is None:
        return ""
    if isinstance(x, datetime):
        return x.strftime("%Y-%m-%d %H:%M:%S")
    s = str(x)
    # nếu dạng RFC3339: 2025-12-26T07:12:34Z -> 2025-12-26 07:12:34
    return s.replace("T", " ").replace("Z", "")


def export_videos_to_excel(
    videos: List[Video],
    file_path: str,
    sheet_name: str = "YouTube Trending",
) -> str:
    p = Path((file_path or "").strip())
    if not p:
        raise ValueError("file_path rỗng.")
    if p.suffix.lower() != ".xlsx":
        raise ValueError("Chỉ hỗ trợ .xlsx (vd: youtube_trending.xlsx).")

    p.parent.mkdir(parents=True, exist_ok=True)

    wb = Workbook()
    ws = wb.active
    ws.title = sheet_name

    # Header
    headers = ["#", "Date", "Title", "Views", "Channel", "Score", "Link"]
    ws.append(headers)

    header_font = Font(bold=True)
    for col in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=col)
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # Rows
    for idx, v in enumerate(videos, start=1):
        published_at = _fmt_date(getattr(v, "published_at", ""))  # optional
        title = getattr(v, "title", "")
        views = getattr(v, "views", 0)
        channel = getattr(v, "channel", "")
        score = getattr(v, "score", 0.0)
        link = getattr(v, "link", "")

        ws.append([idx, published_at, title, views, channel, score, link])

        # hyperlink cho Link
        link_cell = ws.cell(row=ws.max_row, column=7)
        if link:
            link_cell.hyperlink = link
            link_cell.style = "Hyperlink"

    # Freeze header + filter
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    # Format số
    for r in range(2, ws.max_row + 1):
        ws.cell(r, 4).number_format = "#,##0"   # Views
        ws.cell(r, 6).number_format = "0.00"    # Score

    # Auto width (giới hạn để khỏi quá rộng)
    for col in range(1, len(headers) + 1):
        col_letter = get_column_letter(col)
        max_len = 0
        for cell in ws[col_letter]:
            val = "" if cell.value is None else str(cell.value)
            max_len = max(max_len, len(val))
        ws.column_dimensions[col_letter].width = min(max_len + 2, 70)

    wb.save(p)
    return str(p)
