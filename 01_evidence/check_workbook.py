"""Recalculate the workbook with an independent engine and check it against Python. Exit 1 on failure."""
import sys
import formulas, openpyxl
import build_workbook as b, data as d

b.build()
sol = formulas.ExcelModel().loads(str(b.OUT)).finish().calculate()
V = {k.upper(): v for k, v in sol.items()}
def cell(s, r): return float(V[f"'[{b.OUT.name}]{s}'!{r}".upper()].value.item(0))
bad = n = 0
def ck(ok, msg):
    global bad, n
    n += 1
    if not ok: bad += 1; print("FAIL", msg)

F = {r[0]: r[4] for r in d.FACTS}
src = {s[0] for s in d.SOURCES}
ck(len(F) == len(d.FACTS) and len(src) == len(d.SOURCES), "ids unique")
ck([r[0] for r in d.FACTS] == [f"F{i:02d}" for i in range(1, len(d.FACTS)+1)], "ids sequential")
used = {r[7] for r in d.FACTS} | {r[1] for r in d.RESEARCH}
used |= {s for r in d.STEPS for s in r[5].split()} | {s for r in d.FAILURES for s in r[8].split()}
ck(used == src, f"source mismatch {used ^ src}")

non25, non24 = F["F01"]-F["F03"], F["F02"]-F["F04"]
expect = {"nonaws25": non25, "ful_r25": F["F06"]/non25, "ful_r24": F["F07"]/non24, "shp_r25": F["F08"]/non25,
  "shp_r24": F["F09"]/non24, "shp_g": F["F08"]/F["F09"]-1, "turn": F["F05"]*2/(F["F10"]+F["F11"]),
  "dio": 365*(F["F10"]+F["F11"])/2/F["F05"], "wm_turn": F["F56"]*2/(F["F57"]+F["F58"]), "inv_g": F["F12"]/F["F10"]-1,
  "jd_ful25": F["F62"]/F["F60"], "jd_ful24": F["F63"]/F["F61"], "exf_q3": (1+F["F35"])/(1+F["F33"])-1, "qc_g": F["F67"]/F["F68"]-1, "em_g": F["F44"]/F["F45"]-1,
  "tr_em": F["F46"]+F["F48"], "tr_em_g": (F["F46"]+F["F48"])/(F["F47"]+F["F49"])-1, "tr_share": (F["F46"]+F["F48"])/F["F44"]}
for i, m in enumerate(b.metrics(), 2):
    got = cell("Derived_Metrics", f"C{i}"); ck(abs(got-expect[m[0]]) < 1e-9, f"{m[0]} {got} != {expect[m[0]]}")
for i in range(6):
    s, u = F[f"F{22+i}"], F[f"F{28+i}"]
    ck(abs(cell("Quarterly_Trend", f"E{i+2}") - ((1+s)/(1+u)-1)) < 1e-9, f"trend {b.QUARTERS[i]}")

# Cross-checks against what the sources themselves report
ck(round(F["F20"]/F["F16"]-1, 2) == F["F26"], "Q2 2026 shipping growth matches dollar values")
ck(abs(F["F21"]/F["F17"]-1 - F["F27"]) < .006, "Q3 2026 shipping growth matches dollar values")
ck(round(F["F44"]/F["F45"]-1, 2) == .16, "footprint growth equals reported 16%")
ck(round(F["F67"]/F["F68"]-1, 2) == .47, "quick commerce growth equals reported 47%")
ck(round(F["F01"]/F["F02"]-1, 2) == .12, "net sales growth equals reported 12%")

rpn = [x[4]*x[5]*x[6] for x in d.FAILURES]
for i, (x, v) in enumerate(zip(d.FAILURES, rpn), 2):
    ck(cell("Bottleneck_Scoring", f"H{i}") == v and cell("Bottleneck_Scoring", f"I{i}") == 1 + sum(o > v for o in rpn), f"score {x[0]}")
    ck(all(1 <= s <= 5 for s in x[4:7]) and x[1] in {s[0] for s in d.STEPS}, f"range {x[0]}")

import model as m
W = [w for _, w in d.CRITERIA]
ck(abs(sum(W) - 1) < 1e-9, "weights sum to 1")
for i, o in enumerate(d.OPTIONS, 3):
    ck(abs(cell("Options_Scoring", f"I{i}") - m.score(o[4], W)) < 1e-9, f"option {o[0]}")
for k, _, _, lo, base, hi in d.BC_INPUTS:
    ck(lo <= base <= hi, f"input order {k}")
near = lambda a, b: abs(a - b) < 0.01
for i, o in enumerate(m.INITIATIVES, 2):
    ck(all(near(cell("BC_Model", f"{c}{i}"), v) for c, v in zip("BCD", m.annual(o, m.BASE))), f"annual {o}")
    ck(near(cell("BC_Model", f"E{i}"), m.npv(o, m.case("down"))), f"down {o}")
    ck(near(cell("BC_Model", f"F{i}"), m.npv(o, m.BASE)), f"base {o}")
    ck(near(cell("BC_Model", f"G{i}"), m.npv(o, m.case("up"))), f"up {o}")
    ck(near(cell("BC_Model", f"H{i+6}"), m.npv(o, m.BASE)), f"cash flow total equals NPV {o}")
i = 2
for o in m.INITIATIVES:
    for label, k, a, hi_v in m.tornado(o):
        ck(near(cell("Sensitivity", f"C{i}"), a) and near(cell("Sensitivity", f"D{i}"), hi_v), f"tornado {o} {k}"); i += 1
for o, k in (("O1", "o1_split"), ("O2", "o2_inc"), ("O2", "o2_take")):
    ck(abs(m.npv(o, {**m.BASE, k: m.breakeven(o, k)})) < 0.01, f"break-even {k}")
ck(abs(m.combined_npv({**m.BASE, "o2_inc": m.incentive_limit_after_o1()}) - m.npv("O1", m.BASE)) < 0.01, "incentive limit")

# simulation behaves as theory says
rows = m.simulate(30000)
full = [r for r in rows if r["range"] == 4000]
ck(all(a["km"] > b["km"] for a, b in zip(full, full[1:])), "more sites, shorter distance")
ck(all(abs(r["safety"] / full[0]["safety"] - r["sites"] ** .5) < 1e-6 for r in full), "square-root law for safety stock")
one = [r for r in rows if r["sites"] == 1]
ck(all(a["split"] > b["split"] for a, b in zip(one, one[1:])) and one[-1]["split"] == 0, "wider range, fewer splits")

for i, r in enumerate(d.RISKS, 2):
    ck(cell("Risk_Register", f"D{i}") == r[1] * r[2], f"risk {r[0]}")
ck(all(sum(x == "A" for x in r[1:]) == 1 and len(r) == len(d.ROLES) + 1 for r in d.RACI), "one accountable role per activity")
ck({k[5] for k in d.KPI_FRAMEWORK} <= set(d.ROLES), "KPI owners are roles")
ck(all(a < b for _, a, b, *_ in d.ROADMAP) and all(x[2] == y[1] for x, y in zip(d.ROADMAP, d.ROADMAP[1:])), "phases are contiguous")

limit_txt = f"{m.breakeven('O1', 'o1_split'):.0%}"
ck(limit_txt in d.ROADMAP[1][4] and limit_txt in d.KPI_FRAMEWORK[0][6], "pilot gate equals break-even")

for ws in openpyxl.load_workbook(b.OUT):
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None and c.font.name != "Arial": ck(False, f"font {ws.title}!{c.coordinate}")
print(f"{n-bad}/{n} checks passed")
for i, m in enumerate(b.metrics(), 2): print(f"  {m[0]:9s} {cell('Derived_Metrics', f'C{i}'):.4f}")
for i, q in enumerate(b.QUARTERS, 2): print(f"  {q} {cell('Quarterly_Trend', f'E{i}'):+.3%}")
sys.exit(bool(bad))
