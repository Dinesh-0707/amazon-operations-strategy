"""Every figure quoted in the milestone documents must trace to data.py or a derived metric."""
import re, sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d

F = {r[0]: r[4] for r in d.FACTS}
t = (HERE / "diagnosis.md").read_text()
non25, non24 = F["F01"]-F["F03"], F["F02"]-F["F04"]
expect = {
 "$716.9bn": f"${F['F01']/1000:.1f}bn", "$128.7bn": f"${F['F03']/1000:.1f}bn", "61%": f"{F['F34']:.0%}",
 "$34.2bn": f"${F['F11']/1000:.1f}bn", "$38.3bn": f"${F['F10']/1000:.1f}bn", "$42.6bn": f"${F['F12']/1000:.1f}bn",
 "17.5%": f"{F['F08']/non25:.1%}", "18.5%": f"{F['F06']/non25:.1%}", "18.1%": f"{F['F09']/non24:.1%}", "18.6%": f"{F['F07']/non24:.1%}",
 "9.8 times": f"{F['F05']*2/(F['F10']+F['F11']):.1f} times", "37 days": f"{365*(F['F10']+F['F11'])/2/F['F05']:.0f} days",
 "9.3 times": f"{F['F56']*2/(F['F57']+F['F58']):.1f} times", "6.7%": f"{F['F62']/F['F60']:.1%}", "6.1%": f"{F['F63']/F['F61']:.1%}",
 "47%": f"{F['F67']/F['F68']-1:.0%}", "3.6%": f"{1-(1+F['F35'])/(1+F['F33']):.1%}", "11.5%": f"{(F['F46']+F['F48'])/(F['F47']+F['F49'])-1:.1%}",
 "14.9 MtCO2e": f"{F['F46']+F['F48']:.1f} MtCO2e", "16%": f"{F['F44']/F['F45']-1:.0%}", "19.3%": f"{F['F73']:.1%}",
}
bad = [k for k, v in expect.items() if k not in t or k != v]
ids = set(re.findall(r"\bF\d\d\b", t)) - set(F)
quarters_cost_faster = sum(F[f"F{22+i}"] > F[f"F{28+i}"] for i in range(6))
if quarters_cost_faster != 1: bad.append("five of six quarters")
print(f"{len(expect)-len(bad)}/{len(expect)} figures match; unknown fact ids: {sorted(ids)}; mismatches: {bad}")

# the consulting report: hard-typed figures against the fact register and the simulation
import model as m
r = (HERE / "report.md").read_text()
full = [x for x in m.simulate(30000) if x["sites"] == 1]
best_sites = [m.best(m.simulate(n))["sites"] for n in (10000, 30000, 90000)]
checks = {k: k == v and k in r for k, v in expect.items() if k not in ("$34.2bn", "$42.6bn", "37 days", "14.9 MtCO2e")}
checks["14.9 million tonnes"] = round(F["F46"] + F["F48"], 1) == 14.9
checks.update({
 "1.5bn items": F["F36"] == 1.5e9, "$0.45": F["F37"] == 0.45, "85 sites": F["F39"] == 85, "90,000": F["F40"] == 90000,
 "$4bn": F["F42"] == 4000, "300 US": F["F43"] == 300, "52,700": F["F51"] == 52700, "2.4bn": F["F52"] == 2.4e9,
 "3.5% fuel": F["F75"] == .035, "30% above": F["F76"] == .30, "82, down from 83": (F["F69"], F["F70"]) == (82, 83),
 "31.5 to 37.8": (F["F65"], F["F64"]) == (31.5, 37.8), "$38.3bn": round(F["F10"]/1000, 1) == 38.3,
 "26% of": round([x for x in full if x["range"] == 2000][0]["split"], 2) == .26,
 "one site is cheapest; at 30,000, four; at 90,000, eight": best_sites == [1, 4, 8],
})
wrong = [k for k, ok in checks.items() if not ok or (k not in r and k not in str(d.STRATEGY))]
print(f"report: {len(checks)-len(wrong)}/{len(checks)} figures match; mismatches: {wrong}")
sys.exit(bool(bad or ids or wrong))
