"""Read the built deck back and check its figures against the model. Exit 1 on failure."""
import sys
from pathlib import Path
from pptx import Presentation
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d, model as m
from robustness import run

prs = Presentation(HERE.parent / "03_deliverables" / "Amazon_Operations_Executive_Deck.pptx")
text, charts = [], []
for s in prs.slides:
    t = []
    for sh in s.shapes:
        if sh.has_text_frame: t.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table: t += [c.text for r in sh.table.rows for c in r.cells]
        if getattr(sh, "has_chart", False) and sh.has_chart: charts.append([list(x.values) for x in sh.chart.plots[0].series])
    text.append("\n".join(t))

F = {r[0]: r[4] for r in d.FACTS}
usd = lambda v: "about zero" if abs(v) < 5e4 else f"{'-' if v < 0 else '+'}${abs(v)/1e6:.1f}m"
share, oshare = run(), m.option_robustness()
bad, n = [], 0
def ck(slide, needle):
    global n; n += 1
    if needle not in text[slide-1]: bad.append((slide, needle))
slower = sum(F[f"F{22+i}"] < F[f"F{28+i}"] for i in range(6))
for slide, needle in [(2, f"in {slower} of the last 6"), (2, f"into {F['F38']} US regions"), (3, f"${F['F08']/1000:.1f}bn"),
    (3, f"${F['F06']/1000:.1f}bn"), (3, f"{(1+F['F35'])/(1+F['F33'])-1:.1%}"), (4, "90,000"), (4, f"Over {F['F39']} sites"), (4, "Over 300 US"),
    (4, f"${F['F42']/1000:.0f}bn"), (4, "1.5bn"), (6, f"{share['B01']:.0%}"), (6, f"{share['B06']:.0%}"),
    (8, f"{oshare['O1']:.0%}"), (8, f"{oshare['O2']:.0%}"), (10, f"{m.breakeven('O1','o1_split'):.0%}"),
    (10, usd(m.combined_npv() - m.npv('O1', m.BASE))), (10, f"${m.incentive_limit_after_o1():.2f}"), (12, f"stop below {m.breakeven('O1','o1_split'):.0%}")]:
    ck(slide, needle)
for o in m.INITIATIVES:
    ck(10, usd(m.npv(o, m.BASE)))
    for v in m.annual(o, m.BASE): ck(10, f"${v/1e6:.1f}m")
best = [m.best(m.simulate(x))["sites"] for x in (10000, 30000, 90000)]
n += 1
if best != [1, 4, 8]: bad.append((9, f"best sites {best}"))
close = lambda a, b: len(a) == len(b) and all(abs(x-y) < .006 for x, y in zip(a, b))
want = [ [F[f"F{i}"] for i in range(22, 28)], sorted((x[4]*x[5]*x[6] for x in d.FAILURES), reverse=True)[:8],
         sorted((m.score(o[4], [w for _, w in d.CRITERIA]) for o in d.OPTIONS), reverse=True),
         [m.best(m.simulate(10000), sites=k)["cost"] for k in (1, 2, 3, 4, 6, 8)] ]
for i, w in enumerate(want):
    n += 1
    if not close(charts[i][0], w): bad.append(("chart", i))
n += 2
if not 10 <= len(text) <= 12: bad.append(("slide count", len(text)))
if not all(s.has_notes_slide and s.notes_slide.notes_text_frame.text for s in prs.slides): bad.append(("notes", "missing"))
print(f"{len(text)} slides; {n-len(bad)}/{n} checks passed; mismatches: {bad}")
sys.exit(bool(bad))
