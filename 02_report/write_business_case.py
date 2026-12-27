"""Writes options_and_business_case.md. Every figure comes from model.py and data.py."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d, model as m

W = [w for _, w in d.CRITERIA]
share = m.option_robustness()
ranked = sorted(d.OPTIONS, key=lambda o: (-m.score(o[4], W), -share[o[0]]))
mc = {o: m.monte_carlo(o) for o in m.INITIATIVES}
ann = {o: m.annual(o, m.BASE) for o in m.INITIATIVES}
base = {o: m.npv(o, m.BASE) for o in m.INITIATIVES}
down = {o: m.npv(o, m.case("down")) for o in m.INITIATIVES}
up = {o: m.npv(o, m.case("up")) for o in m.INITIATIVES}
usd = lambda x: f"{'-' if x < 0 else ''}${abs(x)/1e6:.1f}m"
pct = lambda x: f"{x:.0%}"
limit = m.incentive_limit_after_o1()
be_split, be_inc = m.breakeven("O1", "o1_split"), m.breakeven("O2", "o2_inc")
o2_after = m.combined_npv() - base["O1"]
o2_free = m.combined_npv({**m.BASE, "o2_inc": 0}) - base["O1"]
names = {o[0]: o[1] for o in d.OPTIONS}

alt = {"Cost-led": (0.45,0.15,0.10,0.05,0.05,0.20), "Customer-led": (0.15,0.45,0.15,0.05,0.05,0.15),
       "Resilience-led": (0.15,0.15,0.40,0.05,0.15,0.10), "Equal weights": (1/6,)*6}
alt_rows = "\n".join(f"| {k} | " + " | ".join(f"{o[0]} {o[1]}" for o in sorted(d.OPTIONS, key=lambda o: -m.score(o[4], v))[:3]) + " |" for k, v in alt.items())

score_rows = "\n".join(f"| {o[0]} {o[1]} | " + " | ".join(str(s) for s in o[4]) + f" | {m.score(o[4], W):.2f} | {pct(share[o[0]])} |" for o in ranked)
option_rows = "\n".join(f"| {o[0]} {o[1]} | {o[2]} | {', '.join(o[3])} | {o[5]} |" for o in d.OPTIONS)

def val(unit, v):
    if unit == "share": return f"{v:.0%}"
    if unit == "USD": return f"${v/1e6:.1f}m" if v >= 1e6 else (f"${v:,.0f}" if v >= 100 else f"${v:.2f}")
    return f"{v:,.2f}" if v < 10 else f"{v:,.0f}"
input_rows = "\n".join(f"| {r[1]} | {val(r[2], r[3])} | {val(r[2], r[4])} | {val(r[2], r[5])} |" for r in d.BC_INPUTS)

sim = m.simulate(30000)
split_by_range = "\n".join(f"| {r['range']:,} of {m.SIM['skus']:,} | {r['split']:.0%} |" for r in sim if r["sites"] == 1)
grid = m.density_grid()
slot_rows = "\n".join(f"| ${s:.2f} | " + " | ".join(f"{n} site{'s' if n > 1 else ''}, {k:,} items" for sl, od, n, k, *_ in grid if sl == s) + " |" for s in sorted({g[0] for g in grid}))
delivery = "\n".join(f"| {names[i]} | {a} | {b} | {c} |" for i, a, b, c in d.DELIVERY)

md = f"""# Options and illustrative business case

**Amazon: Retail Operations and Supply Chain Strategy.** Evidence cut-off: {d.CUTOFF}.

> **Every money figure here is SIMULATED.** It describes one hypothetical metro same-day catchment built from my assumptions. It is not Amazon data, Amazon's results or a saving Amazon has achieved. The simulation and scores are analytical tools, not measurements.

## 1. Answer first

- **Do placement first (O1), behind a pilot gate.** It has the highest score and a simulated five-year NPV of {usd(base['O1'])} on base assumptions. The risk is real: {pct(mc['O1']['loss'])} of trials lose money.
- **Treat consolidation (O2) as a cheap test, not a programme.** Alone it is roughly break-even. Added after placement it subtracts {usd(-o2_after)}, because both remove the same extra parcels. It adds value only if the incentive stays below ${limit:.2f} an order.
- **Do not justify ergonomics (O7) on savings.** It loses {usd(-base['O7'])} on these assumptions. Its case is staff safety and peak reliability.
- **Let density decide the number of sites.** In the simulation the cheapest network has more sites only where orders are dense enough to pay for them.

## 2. Options considered

| Option | What it is | Acts on | Why scored this way |
|---|---|---|---|
{option_rows}

## 3. Weighted scoring

Weights: {", ".join(f"{c} {w:.0%}" for c, w in d.CRITERIA)}. Scores are 1 (weak) to 5 (strong). "Ease of delivery" scores higher when an option is cheaper and quicker.

| Option | Cost | Customer | Resilience | Sustainability | Safety | Ease | Score | In top two |
|---|---|---|---|---|---|---|---|---|
{score_rows}

![Option scores](charts/05_options.svg)

"In top two" comes from 20,000 trials with random weights and every score moved by up to one point.

| Weighting | First | Second | Third |
|---|---|---|---|
{alt_rows}

**Reading.** Placement leads and consolidation is second on the chosen weights. Placement also leads under cost-led, customer-led and equal weights, but is third when resilience is weighted most. Neither result is certain: placement is in the top two in only {pct(share['O1'])} of random trials. The other six are too close to order. I carried **O1 and O2** into the business case, plus **O7** as the test of the diagnosis question: whether something other than placement matters as much.

## 4. Network simulation: how many sites, holding what

A seeded model of one catchment: {m.SIM['skus']:,} items with uneven demand, baskets of varying size, sites placed to shorten distance, safety stock for a {m.SIM['z']} standard-deviation service level. Cost per order covers delivery distance, second parcels, safety-stock holding and site space. **All parameters are assumed** and listed in `model.py`.

![Simulated cost per order by number of sites](charts/06_network.svg)

Space cost per stocked item per site per day is the least knowable assumption, so it is varied sixteen-fold:

| Space cost | 10,000 orders a day | 30,000 | 90,000 |
|---|---|---|---|
{slot_rows}

Second-parcel rate when a single site carries only part of the range:

| Items stocked | Orders needing a second parcel |
|---|---|
{split_by_range}

**What holds across these runs**

- At any given space cost, denser demand supports at least as many sites.
- Cutting the range only pays where space is expensive and demand is not dense, and then second parcels rise sharply.
- Safety stock grows with the square root of the number of sites, a textbook result the model reproduces.

**What the model leaves out:** vehicle routing, site capacity limits, inbound transport to each site, demand correlation and stock-outs at stocked items. These could move the answer either way and have not been tested.

## 5. Business case (SIMULATED)

**Basis.** (The ramp follows the roadmap: a pilot in year 1, scale-up to month 18.) Five years, benefits ramping {", ".join(f"{x:.0%}" for x in d.RAMP)}, one-off cost at the start, running cost every year, no tax or terminal value.

| Assumption | Low | Base | High |
|---|---|---|---|
{input_rows}

A saved parcel avoids only part of its delivery cost, because routes and vehicles do not shrink one parcel at a time. That is the "share saved" assumption.

| Base case | Placement (O1) | Consolidation (O2) | Ergonomics (O7) |
|---|---|---|---|
| Full-year gross benefit | {usd(ann['O1'][0])} | {usd(ann['O2'][0])} | {usd(ann['O7'][0])} |
| Annual running cost, including stock holding | {usd(ann['O1'][1])} | {usd(ann['O2'][1])} | {usd(ann['O7'][1])} |
| One-off cost | {usd(ann['O1'][2])} | {usd(ann['O2'][2])} | {usd(ann['O7'][2])} |
| Five-year NPV | {usd(base['O1'])} | {usd(base['O2'])} | {usd(base['O7'])} |
| All inputs unfavourable together | {usd(down['O1'])} | {usd(down['O2'])} | {usd(down['O7'])} |
| All inputs favourable together | {usd(up['O1'])} | {usd(up['O2'])} | {usd(up['O7'])} |

The last two rows are outer bounds: everything going wrong, or right, at once is very unlikely. The range below is a better guide.

![Range of simulated NPV](charts/08_ranges.svg)

The ranges draw each input independently from its low-base-high range. Real inputs move together, so true spread is probably wider.

### What the placement case depends on

![Tornado chart](charts/07_tornado.svg)

- **Break-even:** placement must remove at least {be_split:.0%} of extra parcels (base {m.BASE['o1_split']:.0%}), other things equal.
- Order volume, parcels per order, share removed and distance saving matter most. Amazon could measure all four; I cannot.

### Consolidation

- Break-even incentive on its own: ${be_inc:.2f} an order, against a base of ${m.BASE['o2_inc']:.2f}. At the base incentive it does not quite pay.
- After placement, the limit falls to ${limit:.2f}. With no incentive it would add {usd(o2_free)}, **but take-up would probably be lower without one**, which this model does not capture.

### Ergonomics

- Even preventing every injury in the model would not quite break even (other inputs at base), so injury savings cannot carry the case.
- The business case does not price pain, long-term harm or legal and reputational risk. It should not be read as a reason to do nothing.

## 6. Implementation requirements and risks

| Initiative | What it needs | Operational risks | How to contain them |
|---|---|---|---|
{delivery}

## 7. What would change the recommendation

- Internal data showing that few orders are split today: placement then has little to remove.
- A pilot removing fewer than {be_split:.0%} of extra parcels: stop.
- Automation reaching its claimed cost gains at scale: revisit O6, which is scored low here mainly on capital and lead time.
- Verified evidence that speed raises returns for Amazon's categories: O4 would move up.
"""
(HERE / "options_and_business_case.md").write_text(md)
print("written")
