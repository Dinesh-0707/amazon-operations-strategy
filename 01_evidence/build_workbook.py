"""Build Amazon_Operations_Evidence.xlsx. Inputs blue, calculations live formulas. Run check_workbook.py after."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L
import data as d
import business_sheets as bs

OUT = Path(__file__).with_name("Amazon_Operations_Evidence.xlsx")
HF, HT = PatternFill("solid", fgColor="1F2937"), Font(name="Arial", bold=True, color="FFFFFF", size=13)
BODY, BLUE = Font(name="Arial", size=13), Font(name="Arial", size=13, color="0000FF")
WRAP = Alignment(wrap_text=True, vertical="top")
THIN = Border(bottom=Side(style="thin", color="E5E7EB"))
PCT, N1 = "0.0%", "#,##0.0"

FROW = {r[0]: i for i, r in enumerate(d.FACTS, 2)}
def f(fid): return f"Fact_Register!$E${FROW[fid]}"

QUARTERS = ["Q2 2025", "Q3 2025", "Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026"]

# key, metric, formula, format, caveat
def metrics():
    nonaws = lambda s, a: f"({f(s)}-{f(a)})"
    return [
     ("nonaws25","Non-AWS net sales FY2025, USD m",f"={nonaws('F01','F03')}","#,##0","Retail plus advertising and subscriptions"),
     ("ful_r25","Fulfilment expense / non-AWS net sales, FY2025",f"={f('F06')}/{nonaws('F01','F03')}",PCT,"Fulfilment includes some non-retail items"),
     ("ful_r24","Fulfilment expense / non-AWS net sales, FY2024",f"={f('F07')}/{nonaws('F02','F04')}",PCT,""),
     ("shp_r25","Shipping cost / non-AWS net sales, FY2025",f"={f('F08')}/{nonaws('F01','F03')}",PCT,""),
     ("shp_r24","Shipping cost / non-AWS net sales, FY2024",f"={f('F09')}/{nonaws('F02','F04')}",PCT,""),
     ("shp_g","Shipping cost growth, FY2025",f"={f('F08')}/{f('F09')}-1",PCT,""),
     ("turn","Inventory turnover FY2025, times (proxy)",f"={f('F05')}/AVERAGE({f('F10')},{f('F11')})",N1,"Cost of sales is wider than cost of goods"),
     ("dio","Days of inventory FY2025 (proxy)",f"=365*AVERAGE({f('F10')},{f('F11')})/{f('F05')}",N1,""),
     ("wm_turn","Walmart inventory turnover FY2026, times",f"={f('F56')}/AVERAGE({f('F57')},{f('F58')})",N1,"Grocery-heavy mix"),
     ("inv_g","Inventory change, Dec 2025 to Sep 2026",f"={f('F12')}/{f('F10')}-1",PCT,"Includes pre-holiday build; not like for like"),
     ("exf_q3","Implied Q3 2026 shipping cost per unit excluding fuel and line-haul inflation",f"=(1+{f('F35')})/(1+{f('F33')})-1",PCT,"Management figure for ex-fuel growth; rounded"),
     ("jd_ful25","JD.com fulfilment expense / net revenues, FY2025",f"={f('F62')}/{f('F60')}",PCT,"JD definition"),
     ("jd_ful24","JD.com fulfilment expense / net revenues, FY2024",f"={f('F63')}/{f('F61')}",PCT,""),
     ("qc_g","Alibaba quick commerce revenue growth, FY2026",f"={f('F67')}/{f('F68')}-1",PCT,"Net of subsidies"),
     ("em_g","Amazon carbon footprint growth, 2025",f"={f('F44')}/{f('F45')}-1",PCT,"Includes AWS build-out"),
     ("tr_em","Transport and distribution emissions 2025, MtCO2e",f"={f('F46')}+{f('F48')}","0.00","Scope 3 lines only; owned fleet is in Scope 1"),
     ("tr_em_g","Transport and distribution emissions growth, 2025",f"=({f('F46')}+{f('F48')})/({f('F47')}+{f('F49')})-1",PCT,""),
     ("tr_share","Transport and distribution share of footprint, 2025",f"=({f('F46')}+{f('F48')})/{f('F44')}",PCT,""),
    ]

def table(ws, hdr, rows, widths):
    for j, v in enumerate(hdr, 1):
        c = ws.cell(1, j, v); c.fill, c.font, c.alignment = HF, HT, WRAP
    for i, r in enumerate(rows, 2):
        for j, v in enumerate(r, 1):
            c = ws.cell(i, j, v); c.font, c.alignment, c.border = BODY, WRAP, THIN
    for j, w in enumerate(widths, 1):
        ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = "A2"

def build():
    wb = Workbook()
    ws = wb.active; ws.title = "README"
    lines = ["Amazon: Retail Operations and Supply Chain Strategy", "Evidence workbook. Prepared by Dinesh Navaneethan.",
     "Independent portfolio work from public information to " + d.CUTOFF + ". Not commissioned by or affiliated with Amazon. No confidential or internal data.",
     "Labels: F company fact, X independent evidence, A analysis.",
     "Status shows how each figure was checked. Do not quote 'Search summary only' figures without saying so.",
     "Blue cells are inputs. Black calculations are live formulas."]
    for i, t in enumerate(lines, 1):
        c = ws.cell(i, 1, t); c.font, c.alignment = BODY, WRAP
    ws["A1"].font = Font(name="Arial", size=24, bold=True); ws.column_dimensions["A"].width = 120

    table(wb.create_sheet("Source_Log"), ["ID","Source","Publisher","Type","Date","Link"], d.SOURCES, [8,62,34,20,16,100])
    ws = wb.create_sheet("Fact_Register")
    table(ws, ["ID","Topic","Fact","Period","Value","Unit","Label","Source","Status","Note"], d.FACTS, [8,14,62,16,18,12,9,10,44,50])
    for r in range(2, ws.max_row + 1):
        c = ws.cell(r, 5); c.font = BLUE
        u = ws.cell(r, 6).value
        c.number_format = PCT if u == "%" else ("#,##0" if isinstance(c.value, int) or c.value >= 1000 else "General")

    M = metrics()
    ws = wb.create_sheet("Derived_Metrics")
    table(ws, ["Key","Metric [A]","Value","Caveat"], [(m[0], m[1], m[2], m[4]) for m in M], [14,62,16,60])
    for i, m in enumerate(M, 2): ws.cell(i, 3).number_format = m[3]

    ws = wb.create_sheet("Quarterly_Trend")
    rows = []
    for i, q in enumerate(QUARTERS):
        r = i + 2
        rows.append((q, f"={f(f'F{16+i}')}", f"={f(f'F{22+i}')}", f"={f(f'F{28+i}')}", f"=(1+C{r})/(1+D{r})-1", f"=C{r}-D{r}"))
    table(ws, ["Quarter","Shipping cost, USD m","Shipping cost growth","Paid unit growth","Implied shipping cost per unit change [A]","Cost growth minus unit growth"], rows, [14,24,24,20,42,30])
    for r in range(2, 8):
        ws.cell(r, 2).number_format = "#,##0"
        for c in (3, 4, 5, 6): ws.cell(r, c).number_format = PCT
    c = ws.cell(9, 1, "Growth rates are published rounded to whole percentages, so the implied change is directional. Q2 2026 includes the June Prime Day and fuel inflation.")
    c.font = BODY

    table(wb.create_sheet("Research_Findings"), ["Finding [X]","Source","Status","How far it applies [A]"], d.RESEARCH, [80,10,44,70])
    table(wb.create_sheet("KPI_Availability"), ["Required measure","What public data allows","What we use","Caution"], d.KPIS, [28,24,52,50])
    table(wb.create_sheet("Gaps_and_Cautions"), ["#","Gap or caution"], list(enumerate(d.GAPS, 1)), [6,120])
    ws = wb.create_sheet("Process_Steps")
    table(ws, ["No.","Step","Lane","What happens","Basis","Sources","What limits it [A]","Early symptom [A]","Data I would request [A]"], d.STEPS, [6,30,20,48,14,12,38,36,48])
    table(wb.create_sheet("Delivery_Routes"), ["Route","Range","Promise","Strength","Where it can break [A]","Basis"], d.ROUTES, [28,30,28,34,44,44])

    ws = wb.create_sheet("Bottleneck_Scoring")
    n = len(d.FAILURES); last = n + 1
    rows = []
    for i, x in enumerate(d.FAILURES, 2):
        rows.append((x[0], x[1], x[2], x[3], x[4], x[5], x[6], f"=E{i}*F{i}*G{i}", f"=RANK(H{i},$H$2:$H${last})", f"=E{i}*F{i}", f"=RANK(J{i},$J$2:$J${last})", x[7], x[8]))
    table(ws, ["ID","Step","Failure mode","Effect","Severity","Likelihood","Hard to detect","Priority number","Rank","Severity x likelihood","Rank without detection","Why [A]","Sources"], rows, [7,7,42,40,13,14,14,14,8,18,18,60,12])
    for r in range(2, last + 1):
        for c in (5, 6, 7): ws.cell(r, c).font = BLUE
    start = last + 2
    for i, row in enumerate([("Scale (my judgement, not Amazon data)",)] + d.SCALES):
        for j, v in enumerate(row):
            c = ws.cell(start + i, 3 + j, v); c.font, c.alignment = BODY, WRAP

    bs.add(wb, table, BODY, BLUE)
    for s in wb.worksheets:
        s.page_setup.orientation, s.page_setup.fitToWidth, s.page_setup.fitToHeight = "landscape", 1, 0
        s.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(OUT)

if __name__ == "__main__":
    build(); print("saved", OUT.name)
