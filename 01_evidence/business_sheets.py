"""Workbook sheets for options and the business case. All business-case figures are SIMULATED."""
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter as L
import data as d, model as m

ROW = {r[0]: i for i, r in enumerate(d.BC_INPUTS, 2)}
COL = {"down": None, "base": "E", "up": None}

def ref(key, which="base", override=None):
    if override and key in override: return f"BC_Inputs!${override[key]}${ROW[key]}"
    if which == "base": c = "E"
    else: c = "D" if (which == "down") != (key in d.ADVERSE) else "F"
    return f"BC_Inputs!${c}${ROW[key]}"

def annual(o, r):
    """Formula strings mirroring model.annual()."""
    orders = f"({r('orders_day')}*365)"
    pp = f"({r('cost_parcel')}*{r('marginal')}+{r('handle')})"
    if o == "O1":
        return (f"{orders}*({r('parcels_order')}-1)*{r('o1_split')}*{pp}+{orders}*{r('parcels_order')}*{r('cost_parcel')}*{r('o1_dist')}",
                f"{r('o1_run')}+{r('o1_stock')}*{r('o1_hold')}", r("o1_one"))
    if o == "O2":
        return (f"{orders}*{r('o2_take')}*({r('o2_saved')}*{pp}-{r('o2_inc')})", r("o2_run"), r("o2_one"))
    return (f"{r('o7_staff')}*{r('o7_rate')}/100*{r('o7_cut')}*{r('o7_case')}+{r('o7_staff')}*{r('o7_leave')}*{r('o7_hire')}",
            r("o7_run"), r("o7_one"))

def factor_R(disc): return "(" + "+".join(f"{v}/(1+{disc})^{t}" for t, v in enumerate(d.RAMP, 1)) + ")"
def factor_A(disc): return "(" + "+".join(f"1/(1+{disc})^{t}" for t in range(1, len(d.RAMP) + 1)) + ")"

def npv_formula(o, which="base", override=None):
    r = lambda k: ref(k, which, override)
    b, run, one = annual(o, r)
    return f"=({b})*{factor_R(r('disc'))}-({run})*{factor_A(r('disc'))}-{one}"

def add(wb, table, BODY, BLUE):
    W = len(d.CRITERIA)
    ws = wb.create_sheet("Options_Scoring")
    n = len(d.OPTIONS); first, last = 3, 2 + n
    rows = [["", "Weight"] + [w for _, w in d.CRITERIA] + ["", "", ""]]
    for i, o in enumerate(d.OPTIONS, first):
        rows.append([o[0], o[1]] + list(o[4]) + [f"=SUMPRODUCT($C$2:${L(2+W)}$2,C{i}:{L(2+W)}{i})", f"=RANK({L(3+W)}{i},${L(3+W)}${first}:${L(3+W)}${last})", o[5]])
    table(ws, ["ID", "Option"] + [c for c, _ in d.CRITERIA] + ["Weighted score", "Rank", "Reason [A]"], rows, [7, 46] + [14]*W + [16, 8, 70])
    for row in range(2, last + 1):
        for c in range(3, 3 + W): ws.cell(row, c).font = BLUE
    for c in range(3, 3 + W): ws.cell(2, c).number_format = "0%"
    for row in range(first, last + 1): ws.cell(row, 3 + W).number_format = "0.00"

    ws = wb.create_sheet("BC_Inputs")
    table(ws, ["Key", "Assumption [SIMULATED]", "Unit", "Low", "Base", "High"], d.BC_INPUTS, [14, 62, 10, 16, 16, 16])
    for row in range(2, ws.max_row + 1):
        for c in (4, 5, 6):
            cell = ws.cell(row, c); cell.font = BLUE
            cell.number_format = "0%" if ws.cell(row, 3).value == "share" else "#,##0.00" if ws.cell(row, 3).value in ("USD", "parcels") and cell.value < 100 else "#,##0"

    ws = wb.create_sheet("BC_Model")
    rows = []
    for i, o in enumerate(m.INITIATIVES, 2):
        b, run, one = annual(o, lambda k: ref(k))
        rows.append([o, "=" + b, "=" + run, "=" + one, npv_formula(o, "down"), npv_formula(o), npv_formula(o, "up")])
    table(ws, ["SIMULATED, USD", "Full-year gross benefit", "Annual running cost", "One-off cost", "5-year NPV, all inputs unfavourable", "5-year NPV, base", "5-year NPV, all inputs favourable"], rows, [30, 22, 20, 18, 30, 20, 30])
    for row in ws.iter_rows(min_row=2, max_row=4, min_col=2):
        for c in row: c.number_format = "#,##0"
    top = 7
    hdr = ["Base cash flow, USD"] + [f"Year {t}" for t in range(0, 6)] + ["Discounted total"]
    for j, v in enumerate(hdr, 1): ws.cell(top, j, v).font = Font(name="Arial", size=13, bold=True)
    for i, o in enumerate(m.INITIATIVES, 1):
        r = top + i; src = 1 + i
        vals = [o, f"=-D{src}"] + [f"=B{src}*{v}-C{src}" for v in d.RAMP]
        vals.append(f"=B{r}+" + "+".join(f"{L(2+t)}{r}/(1+{ref('disc')})^{t}" for t in range(1, 6)))
        for j, v in enumerate(vals, 1):
            c = ws.cell(r, j, v); c.font = BODY; c.number_format = "#,##0"

    ws = wb.create_sheet("Sensitivity")
    rows, i = [], 2
    for o in m.INITIATIVES:
        for label, key, *_ in m.tornado(o):
            rows.append([o, label, npv_formula(o, override={key: "D"}), npv_formula(o, override={key: "F"}), f"=ABS(D{i}-C{i})"]); i += 1
    table(ws, ["Option [SIMULATED]", "Input moved, others at base", "NPV at low input", "NPV at high input", "Swing"], rows, [20, 62, 20, 20, 18])
    for row in ws.iter_rows(min_row=2, min_col=3):
        for c in row: c.number_format = "#,##0"

    ws = wb.create_sheet("Network_Simulation")
    rows = [[30000, r["sites"], r["range"], r["split"], r["safety"], r["km"], r["cost"]] for r in m.simulate(30000)]
    table(ws, ["Orders a day [S]", "Sites", "Items per site", "Orders needing a second parcel", "Safety stock, units", "Mean distance, km", "Cost per order, USD"], rows, [18, 8, 16, 32, 22, 20, 20])
    for row in range(2, ws.max_row + 1):
        for c, f in ((4, "0.0%"), (5, "#,##0"), (6, "0.0"), (7, "0.00")): ws.cell(row, c).number_format = f
    c = ws.cell(ws.max_row + 2, 1, "Values calculated by model.py (seeded), not live formulas. SIMULATED.")
    c.font = BODY

    table(wb.create_sheet("Roadmap"), ["Phase", "From month", "To month", "Work [R]", "Gate to pass [R]"], d.ROADMAP, [16, 14, 14, 70, 60])
    table(wb.create_sheet("Responsibilities"), ["Activity [R]"] + d.ROLES, d.RACI, [38] + [22] * len(d.ROLES))
    table(wb.create_sheet("KPI_Framework"), ["Perspective", "KPI [R]", "Definition", "Lead or lag", "Frequency", "Owner", "Target or trigger"], d.KPI_FRAMEWORK, [18, 42, 44, 12, 12, 24, 42])
    ws = wb.create_sheet("Risk_Register")
    n = len(d.RISKS)
    table(ws, ["Risk", "Likelihood", "Impact", "Score", "Owner", "Mitigation", "Trigger"], [(r[0], r[1], r[2], f"=B{i}*C{i}", r[3], r[4], r[5]) for i, r in enumerate(d.RISKS, 2)], [44, 14, 10, 10, 24, 44, 44])
    for row in range(2, n + 2):
        for col in (2, 3): ws.cell(row, col).font = BLUE
