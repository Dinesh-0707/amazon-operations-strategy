"""Export every figure the deck uses to charts/deck_data.json."""
import json, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d, model as m
from robustness import run

W = [w for _, w in d.CRITERIA]
share = run(); oshare = m.option_robustness()
mc = {o: m.monte_carlo(o) for o in m.INITIATIVES}
out = dict(
  F={r[0]: r[4] for r in d.FACTS},
  fail=[[x[0], x[2], x[4]*x[5]*x[6], share[x[0]]] for x in sorted(d.FAILURES, key=lambda x: (-x[4]*x[5]*x[6], -share[x[0]]))],
  options=[[o[0], o[1], m.score(o[4], W), oshare[o[0]]] for o in sorted(d.OPTIONS, key=lambda o: (-m.score(o[4], W), -oshare[o[0]]))],
  sim={str(n): [[k, m.best(m.simulate(n), sites=k)["cost"]] for k in (1, 2, 3, 4, 6, 8)] for n in (10000, 30000, 90000)},
  bc={o: dict(zip(("benefit", "running", "oneoff"), m.annual(o, m.BASE)), npv=m.npv(o, m.BASE), **mc[o]) for o in m.INITIATIVES},
  be_split=m.breakeven("O1", "o1_split"), limit=m.incentive_limit_after_o1(), o2_after=m.combined_npv() - m.npv("O1", m.BASE),
  base=m.BASE, ramp=d.RAMP, steps=[[s[0], s[1], s[2], s[4]] for s in d.STEPS], roadmap=d.ROADMAP, workstreams=d.WORKSTREAMS,
  strategy=d.STRATEGY, kpis=d.KPI_FRAMEWORK, risks=sorted(d.RISKS, key=lambda r: -r[1]*r[2]),
)
(HERE / "charts" / "deck_data.json").write_text(json.dumps(out, indent=1))
print("deck_data.json written")
