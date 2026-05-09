import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side
)
import os
from datetime import datetime

def generate_excel(results: dict, filename: str = None) -> str:

    company_name = results["company_info"].get("Company", "Unknown")
    
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ClientIQ_{company_name.replace(' ', '_')}_{timestamp}.xlsx"

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Business Intelligence Report"

    # ── Colours ──────────────────────────────────────────
    dark_blue   = "1B3A6B"
    accent_blue = "2E86AB"
    light_blue  = "D6EAF8"
    white       = "FFFFFF"
    light_grey  = "F2F2F2"
    green       = "1E8449"

    # ── Column widths ─────────────────────────────────────
    ws.column_dimensions["A"].width = 35
    ws.column_dimensions["B"].width = 80

    # ── Helper: thin border ───────────────────────────────
    thin = Border(
        left   = Side(style="thin", color="CCCCCC"),
        right  = Side(style="thin", color="CCCCCC"),
        top    = Side(style="thin", color="CCCCCC"),
        bottom = Side(style="thin", color="CCCCCC"),
    )

    # ══════════════════════════════════════════════════════
    # TITLE BLOCK
    # ══════════════════════════════════════════════════════
    ws.merge_cells("A1:B1")
    title_cell = ws["A1"]
    title_cell.value = "🔍 ClientIQ — Business Intelligence Report"
    title_cell.font      = Font(name="Calibri", size=18,
                                bold=True, color=white)
    title_cell.fill      = PatternFill("solid", fgColor=dark_blue)
    title_cell.alignment = Alignment(horizontal="center",
                                     vertical="center")
    ws.row_dimensions[1].height = 45

    # ══════════════════════════════════════════════════════
    # COMPANY INFO BLOCK
    # ══════════════════════════════════════════════════════
    ws.merge_cells("A2:B2")
    sub = ws["A2"]
    sub.value     = "Company Overview"
    sub.font      = Font(name="Calibri", size=12,
                         bold=True, color=white)
    sub.fill      = PatternFill("solid", fgColor=accent_blue)
    sub.alignment = Alignment(horizontal="left",
                              vertical="center", indent=1)
    ws.row_dimensions[2].height = 25

    company_fields = [
        ("Company Name",  results["company_info"].get("Company",  "N/A")),
        ("Website",       results["company_info"].get("Website",  "N/A")),
        ("Industry",      results["company_info"].get("Industry", "N/A")),
        ("Location",      results["company_info"].get("Location", "N/A")),
        ("Report Date",   datetime.now().strftime("%B %d, %Y")),
    ]

    for i, (label, value) in enumerate(company_fields):
        row = 3 + i
        fill = PatternFill("solid",
                           fgColor=light_blue if i % 2 == 0 else white)

        lc = ws.cell(row=row, column=1, value=label)
        lc.font      = Font(name="Calibri", size=11, bold=True,
                            color=dark_blue)
        lc.fill      = fill
        lc.alignment = Alignment(vertical="center", indent=1)
        lc.border    = thin

        vc = ws.cell(row=row, column=2, value=value)
        vc.font      = Font(name="Calibri", size=11)
        vc.fill      = fill
        vc.alignment = Alignment(vertical="center",
                                 wrap_text=True, indent=1)
        vc.border    = thin
        ws.row_dimensions[row].height = 22

    # ══════════════════════════════════════════════════════
    # SPACER ROW
    # ══════════════════════════════════════════════════════
    spacer_row = 3 + len(company_fields)
    ws.row_dimensions[spacer_row].height = 15

    # ══════════════════════════════════════════════════════
    # PARAMETERS HEADER
    # ══════════════════════════════════════════════════════
    header_row = spacer_row + 1
    ws.merge_cells(f"A{header_row}:B{header_row}")
    hr = ws[f"A{header_row}"]
    hr.value     = "Business Intelligence Parameters"
    hr.font      = Font(name="Calibri", size=12,
                        bold=True, color=white)
    hr.fill      = PatternFill("solid", fgColor=accent_blue)
    hr.alignment = Alignment(horizontal="left",
                             vertical="center", indent=1)
    ws.row_dimensions[header_row].height = 25

    # Column labels
    col_label_row = header_row + 1
    for col, label in enumerate(["Parameter", "Research Finding"], 1):
        c = ws.cell(row=col_label_row, column=col, value=label)
        c.font      = Font(name="Calibri", size=11,
                           bold=True, color=white)
        c.fill      = PatternFill("solid", fgColor=dark_blue)
        c.alignment = Alignment(horizontal="center",
                                vertical="center")
        c.border    = thin
    ws.row_dimensions[col_label_row].height = 22

    # ══════════════════════════════════════════════════════
    # PARAMETER ROWS
    # ══════════════════════════════════════════════════════
    data_start = col_label_row + 1
    for i, (param, answer) in enumerate(
            results["parameters"].items()):
        row  = data_start + i
        fill = PatternFill("solid",
                           fgColor=light_grey if i % 2 == 0 else white)

        pc = ws.cell(row=row, column=1, value=param)
        pc.font      = Font(name="Calibri", size=10,
                            bold=True, color=dark_blue)
        pc.fill      = fill
        pc.alignment = Alignment(vertical="top",
                                 wrap_text=True, indent=1)
        pc.border    = thin

        ac = ws.cell(row=row, column=2, value=answer)
        ac.font      = Font(name="Calibri", size=10)
        ac.fill      = fill
        ac.alignment = Alignment(vertical="top",
                                 wrap_text=True, indent=1)
        ac.border    = thin
        ws.row_dimensions[row].height = 60

    # ══════════════════════════════════════════════════════
    # FOOTER
    # ══════════════════════════════════════════════════════
    footer_row = data_start + len(results["parameters"]) + 1
    ws.merge_cells(f"A{footer_row}:B{footer_row}")
    fc = ws[f"A{footer_row}"]
    fc.value     = f"Generated by ClientIQ  •  {datetime.now().strftime('%B %d, %Y %I:%M %p')}"
    fc.font      = Font(name="Calibri", size=9,
                        italic=True, color="888888")
    fc.alignment = Alignment(horizontal="center")
    ws.row_dimensions[footer_row].height = 20

    # ══════════════════════════════════════════════════════
    # SAVE
    # ══════════════════════════════════════════════════════
    wb.save(filename)
    print(f"✅ Excel report saved: {filename}")
    return filename