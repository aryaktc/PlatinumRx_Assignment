"""
Generate Ticket_Analysis.xlsx with:
  - Sheet 1: ticket data
  - Sheet 2: feedbacks data with VLOOKUP formula
  - Sheet 3: outlet_analysis with COUNTIFS formulas for same-day & same-hour counts
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime

wb = openpyxl.Workbook()

# ─── Styling ───
header_font = Font(name='Calibri', bold=True, color='FFFFFF', size=11)
header_fill = PatternFill(start_color='2F5496', end_color='2F5496', fill_type='solid')
header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
thin_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def style_header(ws, row, cols):
    for col in range(1, cols + 1):
        cell = ws.cell(row=row, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
        cell.border = thin_border

def style_data_row(ws, row, cols):
    for col in range(1, cols + 1):
        cell = ws.cell(row=row, column=col)
        cell.border = thin_border
        cell.alignment = Alignment(horizontal='center', vertical='center')


# ═══════════════════════════════════════════════
# SHEET 1: ticket
# ═══════════════════════════════════════════════
ws_ticket = wb.active
ws_ticket.title = "ticket"

ticket_headers = ['ticket_id', 'created_at', 'closed_at', 'outlet_id', 'cms_id']
ws_ticket.append(ticket_headers)
style_header(ws_ticket, 1, len(ticket_headers))

ticket_data = [
    ['isu-sjd-457', datetime(2021, 8, 19, 16, 45, 43), datetime(2021, 8, 22, 12, 33, 32), 'wrqy-juv-978', 'vew-iuvd-12'],
    ['qer-fal-092', datetime(2021, 8, 21, 11, 9, 22),  datetime(2021, 8, 21, 17, 13, 45), '8woh-k3u-23b', ''],
    ['tic-abc-001', datetime(2021, 8, 19, 9, 30, 0),   datetime(2021, 8, 19, 9, 45, 0),   'wrqy-juv-978', 'cms-abc-01'],
    ['tic-abc-002', datetime(2021, 8, 20, 14, 0, 0),   datetime(2021, 8, 20, 18, 30, 0),  '8woh-k3u-23b', 'cms-abc-02'],
    ['tic-abc-003', datetime(2021, 8, 20, 10, 15, 0),  datetime(2021, 8, 21, 11, 0, 0),   'wrqy-juv-978', 'cms-abc-03'],
    ['tic-abc-004', datetime(2021, 8, 21, 8, 0, 0),    datetime(2021, 8, 21, 8, 50, 0),   '8woh-k3u-23b', 'cms-abc-04'],
    ['tic-abc-005', datetime(2021, 8, 22, 16, 0, 0),   datetime(2021, 8, 22, 16, 30, 0),  'wrqy-juv-978', 'cms-abc-05'],
    ['tic-abc-006', datetime(2021, 8, 22, 11, 0, 0),   datetime(2021, 8, 23, 9, 0, 0),    '8woh-k3u-23b', 'cms-abc-06'],
    ['tic-abc-007', datetime(2021, 8, 23, 14, 30, 0),  datetime(2021, 8, 23, 14, 55, 0),  'wrqy-juv-978', 'cms-abc-07'],
    ['tic-abc-008', datetime(2021, 8, 23, 9, 0, 0),    datetime(2021, 8, 23, 12, 0, 0),   '8woh-k3u-23b', 'cms-abc-08'],
]

for i, row_data in enumerate(ticket_data, start=2):
    for j, val in enumerate(row_data, start=1):
        ws_ticket.cell(row=i, column=j, value=val)
    style_data_row(ws_ticket, i, len(ticket_headers))
    # Format datetime columns
    ws_ticket.cell(row=i, column=2).number_format = 'YYYY-MM-DD HH:MM:SS'
    ws_ticket.cell(row=i, column=3).number_format = 'YYYY-MM-DD HH:MM:SS'

# Auto-fit column widths
for col_idx, header in enumerate(ticket_headers, start=1):
    ws_ticket.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = 22


# ═══════════════════════════════════════════════
# SHEET 2: feedbacks
# ═══════════════════════════════════════════════
ws_feedbacks = wb.create_sheet("feedbacks")

feedback_headers = ['cms_id', 'feedback_at', 'feedback_rating', 'ticket_created_at']
ws_feedbacks.append(feedback_headers)
style_header(ws_feedbacks, 1, len(feedback_headers))

feedback_data = [
    ['vew-iuvd-12', datetime(2021, 8, 21, 13, 26, 48), 3],
    ['cms-abc-01',  datetime(2021, 8, 20, 10, 0, 0),   5],
    ['cms-abc-02',  datetime(2021, 8, 21, 9, 30, 0),   4],
    ['cms-abc-03',  datetime(2021, 8, 22, 14, 0, 0),   2],
    ['cms-abc-04',  datetime(2021, 8, 22, 10, 15, 0),  5],
    ['cms-abc-05',  datetime(2021, 8, 23, 9, 0, 0),    4],
    ['cms-abc-07',  datetime(2021, 8, 24, 11, 0, 0),   3],
    ['cms-abc-08',  datetime(2021, 8, 24, 15, 30, 0),  1],
]

for i, row_data in enumerate(feedback_data, start=2):
    for j, val in enumerate(row_data, start=1):
        ws_feedbacks.cell(row=i, column=j, value=val)
    style_data_row(ws_feedbacks, i, len(feedback_headers))
    ws_feedbacks.cell(row=i, column=2).number_format = 'YYYY-MM-DD HH:MM:SS'

    # Column D: VLOOKUP formula to pull created_at from ticket sheet
    # VLOOKUP(A2, ticket!E:B, ...) won't work because VLOOKUP searches leftmost col.
    # Use INDEX-MATCH instead for flexibility.
    row_num = i
    formula = f'=IFERROR(INDEX(ticket!B:B, MATCH(A{row_num}, ticket!E:E, 0)), "Not Found")'
    ws_feedbacks.cell(row=row_num, column=4, value=formula)
    ws_feedbacks.cell(row=row_num, column=4).number_format = 'YYYY-MM-DD HH:MM:SS'

for col_idx, header in enumerate(feedback_headers, start=1):
    ws_feedbacks.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = 22


# ═══════════════════════════════════════════════
# SHEET 3: outlet_analysis
# ═══════════════════════════════════════════════
ws_analysis = wb.create_sheet("outlet_analysis")

analysis_headers = [
    'outlet_id',
    'Tickets Created & Closed Same Day',
    'Tickets Created & Closed Same Hour'
]
ws_analysis.append(analysis_headers)
style_header(ws_analysis, 1, len(analysis_headers))

# We'll add helper columns on the ticket sheet first
# Add headers for helper columns on ticket sheet
ws_ticket.cell(row=1, column=6, value='same_day')
ws_ticket.cell(row=1, column=7, value='same_hour')
ws_ticket.cell(row=1, column=6).font = header_font
ws_ticket.cell(row=1, column=6).fill = header_fill
ws_ticket.cell(row=1, column=6).alignment = header_alignment
ws_ticket.cell(row=1, column=6).border = thin_border
ws_ticket.cell(row=1, column=7).font = header_font
ws_ticket.cell(row=1, column=7).fill = header_fill
ws_ticket.cell(row=1, column=7).alignment = header_alignment
ws_ticket.cell(row=1, column=7).border = thin_border
ws_ticket.column_dimensions['F'].width = 14
ws_ticket.column_dimensions['G'].width = 14

for i in range(2, 2 + len(ticket_data)):
    # same_day: TRUE if INT(created_at) == INT(closed_at)
    ws_ticket.cell(row=i, column=6, value=f'=INT(B{i})=INT(C{i})')
    # same_hour: TRUE if same_day AND HOUR(created_at) == HOUR(closed_at)
    ws_ticket.cell(row=i, column=7, value=f'=AND(F{i}, HOUR(B{i})=HOUR(C{i}))')
    ws_ticket.cell(row=i, column=6).border = thin_border
    ws_ticket.cell(row=i, column=7).border = thin_border
    ws_ticket.cell(row=i, column=6).alignment = Alignment(horizontal='center')
    ws_ticket.cell(row=i, column=7).alignment = Alignment(horizontal='center')

# List unique outlets
outlets = ['wrqy-juv-978', '8woh-k3u-23b']

for idx, outlet in enumerate(outlets, start=2):
    ws_analysis.cell(row=idx, column=1, value=outlet)
    # Count of tickets created & closed same day for this outlet
    ws_analysis.cell(
        row=idx, column=2,
        value=f'=COUNTIFS(ticket!D:D, A{idx}, ticket!F:F, TRUE)'
    )
    # Count of tickets created & closed same hour for this outlet
    ws_analysis.cell(
        row=idx, column=3,
        value=f'=COUNTIFS(ticket!D:D, A{idx}, ticket!G:G, TRUE)'
    )
    style_data_row(ws_analysis, idx, len(analysis_headers))

for col_idx in range(1, len(analysis_headers) + 1):
    ws_analysis.column_dimensions[openpyxl.utils.get_column_letter(col_idx)].width = 38


# ═══════════════════════════════════════════════
# SHEET 4: Solution Notes (documentation)
# ═══════════════════════════════════════════════
ws_notes = wb.create_sheet("Solution_Notes")

notes = [
    ["SPREADSHEET PROFICIENCY - SOLUTION NOTES"],
    [""],
    ["Question 1: Populate ticket_created_at in feedbacks table"],
    ["─" * 60],
    ["The feedbacks sheet and ticket sheet share the 'cms_id' column as a common key."],
    ["We use INDEX-MATCH (instead of VLOOKUP) because cms_id is not the leftmost column in the ticket sheet."],
    [""],
    ["Formula used (in feedbacks!D2):"],
    ['=IFERROR(INDEX(ticket!B:B, MATCH(A2, ticket!E:E, 0)), "Not Found")'],
    [""],
    ["Explanation:"],
    ["• MATCH(A2, ticket!E:E, 0)  →  Finds the row in the ticket sheet where cms_id matches."],
    ["• INDEX(ticket!B:B, ...)    →  Returns the created_at value from that row."],
    ["• IFERROR(..., \"Not Found\")→  Handles cases where no matching cms_id exists."],
    [""],
    [""],
    ["Question 2a: Outlet-wise count of tickets created & closed on the SAME DAY"],
    ["─" * 60],
    ["Step 1: Add helper column 'same_day' in ticket sheet:"],
    ["  Formula: =INT(B2)=INT(C2)"],
    ["  INT() strips the time portion, so if Both dates are on the same calendar day → TRUE"],
    [""],
    ["Step 2: Use COUNTIFS on the outlet_analysis sheet:"],
    ["  Formula: =COUNTIFS(ticket!D:D, A2, ticket!F:F, TRUE)"],
    ["  This counts tickets where outlet matches AND same_day is TRUE."],
    [""],
    [""],
    ["Question 2b: Outlet-wise count of tickets created & closed in the SAME HOUR of the SAME DAY"],
    ["─" * 60],
    ["Step 1: Add helper column 'same_hour' in ticket sheet:"],
    ["  Formula: =AND(F2, HOUR(B2)=HOUR(C2))"],
    ["  Checks both: same day (from F column) AND same hour."],
    [""],
    ["Step 2: Use COUNTIFS on the outlet_analysis sheet:"],
    ["  Formula: =COUNTIFS(ticket!D:D, A2, ticket!G:G, TRUE)"],
    ["  This counts tickets where outlet matches AND same_hour is TRUE."],
]

for i, row in enumerate(notes, start=1):
    ws_notes.cell(row=i, column=1, value=row[0])
    if i == 1:
        ws_notes.cell(row=i, column=1).font = Font(bold=True, size=14, color='2F5496')
    elif row[0].startswith("Question"):
        ws_notes.cell(row=i, column=1).font = Font(bold=True, size=12, color='2F5496')

ws_notes.column_dimensions['A'].width = 80


# ═══════════════════════════════════════════════
# Save the workbook
# ═══════════════════════════════════════════════
output_path = r"c:\Users\HP\OneDrive\Desktop\Data Analyst\Spreadsheets\Ticket_Analysis.xlsx"
wb.save(output_path)
print(f"✅ Workbook saved to: {output_path}")
