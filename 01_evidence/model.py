"""Business case and network simulation. SIMULATED: a hypothetical catchment, not Amazon data."""
import math, random
import data as d

BASE = {r[0]: r[4] for r in d.BC_INPUTS}
INITIATIVES = ("O1", "O2", "O7")

def annual(o, v):
    """(full-year gross benefit, annual running cost, one-off cost), USD."""
    orders = v["orders_day"] * 365
    per_parcel = v["cost_parcel"] * v["marginal"] + v["handle"]
    if o == "O1":
        saved = orders * (v["parcels_order"] - 1) * v["o1_split"]
        dist = orders * v["parcels_order"] * v["cost_parcel"] * v["o1_dist"]
        return saved * per_parcel + dist, v["o1_run"] + v["o1_stock"] * v["o1_hold"], v["o1_one"]
    if o == "O2":
        chosen = orders * v["o2_take"]
        return chosen * (v["o2_saved"] * per_parcel - v["o2_inc"]), v["o2_run"], v["o2_one"]
    injuries = v["o7_staff"] * v["o7_rate"] / 100 * v["o7_cut"] * v["o7_case"]
    return injuries + v["o7_staff"] * v["o7_leave"] * v["o7_hire"], v["o7_run"], v["o7_one"]

def factors(r):
    return (sum(m / (1 + r) ** t for t, m in enumerate(d.RAMP, 1)), sum((1 + r) ** -t for t in range(1, len(d.RAMP) + 1)))

def npv(o, v):
    b, run, one = annual(o, v)
    R, A = factors(v["disc"])
    return b * R - run * A - one

def case(which):
    """All inputs at their unfavourable (low) or favourable (high) end together."""
    out = {}
    for k, _, _, lo, base, hi in d.BC_INPUTS:
        bad, good = (hi, lo) if k in d.ADVERSE else (lo, hi)
        out[k] = {"down": bad, "base": base, "up": good}[which]
    return out

def tornado(o):
    rows = []
    for k, label, _, lo, _, hi in d.BC_INPUTS:
        a, b = npv(o, {**BASE, k: lo}), npv(o, {**BASE, k: hi})
        if abs(a - b) > 1: rows.append((label, k, a, b))
    return sorted(rows, key=lambda r: -abs(r[2] - r[3]))

def breakeven(o, key):
    """Value of one input that makes NPV zero, holding the rest at base. NPV is linear in it."""
    a, b = npv(o, {**BASE, key: 0.0}), npv(o, {**BASE, key: 1.0})
    return -a / (b - a)

def combined_npv(v=BASE):
    """O1 and O2 both remove extra parcels: O2 gets only the share of extra parcels O1 leaves."""
    left = 1 - v["o1_split"]
    return npv("O1", v) + npv("O2", {**v, "o2_saved": v["o2_saved"] * left})

def incentive_limit_after_o1(v=BASE):
    """Largest O2 incentive at which adding O2 to O1 still adds value."""
    f = lambda x: combined_npv({**v, "o2_inc": x}) - npv("O1", v)
    return -f(0.0) / (f(1.0) - f(0.0))

def monte_carlo(o, trials=20000, seed=11):
    """Each input drawn from a triangular distribution on its low-base-high range, independently."""
    rng = random.Random(seed)
    xs = sorted(npv(o, {k: rng.triangular(lo, hi, base) for k, _, _, lo, base, hi in d.BC_INPUTS}) for _ in range(trials))
    return {"p10": xs[trials // 10], "p50": xs[trials // 2], "p90": xs[9 * trials // 10], "loss": sum(x < 0 for x in xs) / trials}

# ---- option scoring ----
def score(scores, weights):
    return sum(s * w for s, w in zip(scores, weights))

def option_robustness(trials=20000, seed=5):
    """Random weights (uniform over all mixes) and scores moved by -1, 0 or +1. Share of trials in top two."""
    rng, hits = random.Random(seed), {o[0]: 0 for o in d.OPTIONS}
    for _ in range(trials):
        w = [rng.expovariate(1) for _ in d.CRITERIA]; t = sum(w); w = [x / t for x in w]
        res = [(score([min(5, max(1, s + rng.choice((-1, 0, 1)))) for s in o[4]], w), rng.random(), o[0]) for o in d.OPTIONS]
        for _, _, k in sorted(res, reverse=True)[:2]:
            hits[k] += 1
    return {k: n / trials for k, n in hits.items()}

# ---- network simulation ----
SIM = {"skus": 4000, "zipf": 0.9, "mean_extra_items": 1.6, "baskets": 20000, "area_km": 60,
       "lead_days": 1.0, "z": 2.05, "unit_value": 12.0, "holding": 0.20,
       "cost_km": 0.18, "drop_base": 2.6, "split_cost": 3.3, "site_day": 5000.0, "slot_day": 1.5}

def _layout(n, area, rng):
    """Place n sites with k-means on uniform demand points; return mean straight-line distance, km."""
    pts = [(rng.random() * area, rng.random() * area) for _ in range(3000)]
    sites = rng.sample(pts, n)
    for _ in range(25):
        groups = [[] for _ in sites]
        for p in pts:
            groups[min(range(n), key=lambda i: math.dist(p, sites[i]))].append(p)
        sites = [(sum(x for x, _ in g) / len(g), sum(y for _, y in g) / len(g)) if g else s for g, s in zip(groups, sites)]
    return sum(min(math.dist(p, s) for s in sites) for p in pts) / len(pts)

def simulate(orders_day, sites=(1, 2, 3, 4, 6, 8), ranges=(500, 1000, 2000, 3000, 4000), seed=3):
    """For each (number of sites, items stocked per site): split rate, safety stock, distance, cost per order."""
    S = SIM
    rng = random.Random(seed)
    w = [1 / (i + 1) ** S["zipf"] for i in range(S["skus"])]; tot = sum(w); p = [x / tot for x in w]
    cum, c = [], 0.0
    for x in p:
        c += x; cum.append(c)
    baskets = []  # deepest (least popular) item in each basket decides whether one site can fill it
    units = 0
    for _ in range(S["baskets"]):
        n, q, L = 1, rng.random(), math.exp(-S["mean_extra_items"])
        while q > L:  # Poisson extra items
            n += 1; q *= rng.random()
        baskets.append(max(rng.choices(range(S["skus"]), cum_weights=cum, k=n))); units += n
    units_order = units / len(baskets)
    dist = {n: _layout(n, S["area_km"], random.Random(seed + n)) for n in sites}
    out = []
    for n in sites:
        for K in ranges:
            split = sum(b >= K for b in baskets) / len(baskets)
            daily = orders_day * units_order
            safety = sum(S["z"] * math.sqrt(daily * p[i] / n * S["lead_days"]) for i in range(K)) * n  # Poisson demand
            cost = {
              "delivery": S["drop_base"] + S["cost_km"] * dist[n],
              "splits": split * S["split_cost"],
              "stock": safety * S["unit_value"] * S["holding"] / 365 / orders_day,
              "buildings": n * (S["site_day"] + K * S["slot_day"]) / orders_day,
            }
            out.append({"sites": n, "range": K, "split": split, "safety": safety, "km": dist[n], "cost": sum(cost.values()), **cost})
    return out

def density_grid(densities=(10000, 30000, 90000), slots=(0.5, 1.5, 4.0, 8.0)):
    """Cheapest (sites, range) for each order density and space cost per stocked item."""
    keep, out = SIM["slot_day"], []
    for s in slots:
        SIM["slot_day"] = s
        for od in densities:
            b = best(simulate(od))
            out.append((s, od, b["sites"], b["range"], b["split"], b["cost"]))
    SIM["slot_day"] = keep
    return out

def best(rows, **fix):
    return min((r for r in rows if all(r[k] == v for k, v in fix.items())), key=lambda r: r["cost"])

if __name__ == "__main__":
    for o in INITIATIVES:
        print(o, "annual", [round(x) for x in annual(o, BASE)], "npv", round(npv(o, BASE)), "down", round(npv(o, case("down"))), "up", round(npv(o, case("up"))), monte_carlo(o))
    print("combined", round(combined_npv()))
    for k, o in (("o1_split", "O1"), ("o2_inc", "O2"), ("o2_take", "O2"), ("o7_cut", "O7")):
        print("breakeven", k, breakeven(o, k))
    r = option_robustness(); W = [w for _, w in d.CRITERIA]
    for o in sorted(d.OPTIONS, key=lambda o: -score(o[4], W)):
        print(o[0], round(score(o[4], W), 2), f"{r[o[0]]:.0%}", o[1])
    for od in (10000, 30000, 90000):
        rows = simulate(od); b = best(rows)
        print("density", od, {k: round(v, 3) for k, v in b.items()})
        print("  best by sites", [(n, best(rows, sites=n)["range"], round(best(rows, sites=n)["cost"], 2)) for n in (1, 2, 3, 4, 6, 8)])
