"""Report visuals as SVG, drawn from ../01_evidence/data.py. Run: python make_charts.py"""
import sys, textwrap
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "01_evidence"))
import data as d
from robustness import run
import model as m

OUT = HERE / "charts"; OUT.mkdir(exist_ok=True)
INK, MUTED, LINE, AMB, GREY, TINT, WHITE = "#191919", "#666666", "#e6e6e6", "#b45309", "#a8a29e", "#fdf6e3", "#ffffff"
F = {r[0]: r[4] for r in d.FACTS}

def text(x, y, s, size=13, fill=INK, anchor="start", bold=False):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{escape(str(s))}</text>'

def lines(x, y, s, width, size=12, fill=INK, anchor="start", bold=False, lh=15):
    return "".join(text(x, y + i*lh, t, size, fill, anchor, bold) for i, t in enumerate(textwrap.wrap(s, width)))

def rect(x, y, w, h, fill=WHITE, stroke="none", dash=False, rx=4, sw=1.4):
    da = ' stroke-dasharray="6 4"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>'

def path(dd, stroke=MUTED, sw=1.4, arrow=True, dash=False):
    a = ' marker-end="url(#a)"' if arrow else ""
    da = ' stroke-dasharray="5 4"' if dash else ""
    return f'<path d="{dd}" fill="none" stroke="{stroke}" stroke-width="{sw}"{a}{da}/>'

def save(name, w, h, body, title):
    defs = f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{MUTED}"/></marker></defs>'
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif" role="img">'
        f'<title>{escape(title)}</title>{defs}{rect(0,0,w,h,WHITE,rx=0)}{body}</svg>')

# 1 quarterly: shipping cost growth against paid unit growth
def quarterly():
    q = ["Q2 2025","Q3 2025","Q4 2025","Q1 2026","Q2 2026","Q3 2026"]
    base, k = 250, 1000
    b = rect(20,14,12,12,AMB,rx=2) + text(38,25,"Shipping cost growth") + rect(200,14,12,12,GREY,rx=2) + text(218,25,"Paid unit growth")
    for i, name in enumerate(q):
        x = 40 + i*112
        for j, (fid, col) in enumerate(((f"F{22+i}", AMB), (f"F{28+i}", GREY))):
            h = F[fid]*k; bx = x + j*34
            b += rect(bx, base-h, 32, h, col, rx=3) + text(bx+16, base-h-6, f"{F[fid]:.0%}", 13, anchor="middle")
        b += text(x+33, base+20, name, 13, MUTED, "middle")
    b += path(f"M30 {base}H700", LINE, arrow=False)
    save("01_quarterly", 720, 285, b, "Amazon shipping cost growth and paid unit growth, year on year, Q2 2025 to Q3 2026")

# 2 driver tree
def tree():
    drivers = [
     ("Distance per unit", "Is stock in the right region and tier?", "B01"),
     ("Units per parcel", "Is one order one parcel?", "B02, B03"),
     ("Drops per route", "Is there enough density to fill a route?", "B09, B10"),
     ("Handling and station productivity", "Can sites absorb peak, safely?", "B05, B06, B13"),
     ("Second journeys", "How much comes back, and what is it worth?", "B07, B08"),
     ("Input prices and shocks", "Fuel, wages, weather, trade measures", "B11, B12, B14"),
    ]
    b = rect(16,184,190,76,TINT,AMB) + lines(111,214,"Cost to serve per delivered unit",22,14,anchor="middle",bold=True,lh=18)
    for i, (name, q, ids) in enumerate(drivers):
        y = 16 + i*70
        b += path(f"M206 222H236V{y+28}H266")
        b += rect(268,y,436,56,WHITE,AMB if i in (0, 1, 4) else GREY)
        b += text(282,y+22,name,14,bold=True) + text(282,y+43,q,12,MUTED) + text(692,y+22,ids,12,MUTED,"end")
    b += text(268,450,"Amber: the drivers my working hypothesis points to.",12,AMB) + text(268,470,"Inbound reliability (B04) feeds distance and units per parcel.",12,MUTED)
    save("02_driver_tree", 720, 484, b, "Drivers of cost to serve per delivered unit, linked to failure modes")

# 3 swimlane process map, top to bottom
def process_map():
    lanes = ["Customer", "Planning systems", "Fulfilment site", "Transport"]
    LW, TOP, RH = 176, 48, 96
    row_of = {1:0, 2:1, 3:2, 4:3, 5:4, 6:5, 7:6, 8:7}
    ids = {}
    for x in d.FAILURES: ids.setdefault(x[1], []).append(x[0])
    b = ""
    for i, l in enumerate(lanes):
        x = 8 + i*LW
        b += rect(x, 8, LW-6, 30, INK) + text(x+(LW-6)/2, 28, l, 13, WHITE, "middle", True)
        b += rect(x, TOP-4, LW-6, RH*8, "#f7f6f3", rx=4)
    pos = {}
    for no, name, lane, what, basis, *_ in d.STEPS:
        li = lanes.index(lane); x = 8 + li*LW + 8; y = TOP + row_of[no]*RH + 6
        pos[no] = (x, y)
    BW, BH = LW-22, 66
    def mid(n): x, y = pos[n]; return x+BW/2, y
    for a, c in ((1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)):
        ax, ay = mid(a); cx, cy = mid(c)
        if abs(ax-cx) < 1: b += path(f"M{ax} {ay+BH}V{cy-2}")
        else: b += path(f"M{ax} {ay+BH}V{ay+BH+15}H{cx}V{cy-2}")
    # returns loop back into stock
    rx_, ry = pos[8]; sx, sy = pos[3]
    far = 8 + 4*LW - 2
    b += path(f"M{rx_+BW/2} {ry+BH}V{ry+BH+16}H{far}V{sy-16}H{sx+BW/2+30}V{sy-2}", AMB, dash=True)
    b += text(far-6, ry+BH+30, "Resellable returns go back into stock", 12, AMB, "end")
    for no, name, lane, what, basis, *_ in d.STEPS:
        x, y = pos[no]
        b += rect(x, y, BW, BH, WHITE, INK, dash=(basis == "Assumed"))
        b += lines(x+9, y+19, f"{no}. {name}", 21, 13, bold=True, lh=16)
        b += text(x+9, y+57, "Risks: " + ", ".join(i for i in ids.get(no, [])), 11, AMB)
    h = TOP + RH*8 + 62
    b += rect(12, h-28, 34, 18, WHITE, INK) + text(54, h-15, "Documented by Amazon", 12)
    b += rect(230, h-28, 34, 18, WHITE, INK, dash=True) + text(272, h-15, "Assumed (my reconstruction)", 12)
    b += text(500, h-15, "B01 to B14: see failure scoring", 12, AMB)
    save("03_process_map", 720, h, b, "Swimlane map of one US everyday-essentials order, from inbound stock to return")

# 4 failure priority
def priority():
    share = run()
    rows = sorted(d.FAILURES, key=lambda x: (-x[4]*x[5]*x[6], -share[x[0]]))
    b = text(250, 22, "Priority number (severity × likelihood × detection)", 12, MUTED) + text(712, 22, "In top five", 12, MUTED, "end")
    for i, x in enumerate(rows):
        y = 36 + i*31; v = x[4]*x[5]*x[6]; col = AMB if x[0] in ("B01","B06") else GREY
        b += text(8, y+15, x[0], 12, MUTED) + text(44, y+15, x[2] if len(x[2]) <= 44 else x[2][:43].rsplit(" ",1)[0]+"…", 12)
        b += rect(338, y+2, v*5.4, 18, col, rx=3) + text(344+v*5.4, y+16, v, 12)
        b += text(712, y+16, f"{share[x[0]]:.0%}", 12, anchor="end")
    save("04_priority", 720, 36+31*len(rows)+10, b, "Failure modes ranked by priority number, with share of 20,000 perturbed trials in the top five")

# 5 option scores
def options():
    share = m.option_robustness(); W = [w for _, w in d.CRITERIA]
    rows = sorted(d.OPTIONS, key=lambda o: (-m.score(o[4], W), -share[o[0]]))
    b = text(346, 22, "Weighted score (1 to 5)", 12, MUTED) + text(712, 22, "In top two", 12, MUTED, "end")
    for i, o in enumerate(rows):
        y = 36 + i*31; v = m.score(o[4], W)
        b += text(8, y+15, o[0], 12, MUTED) + text(40, y+15, o[1], 12)
        b += rect(346, y+2, round(v*66, 1), 18, AMB if i < 2 else GREY, rx=3) + text(352+v*66, y+16, f"{v:.2f}", 12)
        b += text(712, y+16, f"{share[o[0]]:.0%}", 12, anchor="end")
    save("05_options", 720, 36+31*len(rows)+10, b, "Eight options by weighted score, with share of random-weight trials in the top two")

# 6 network simulation
def network():
    cols = {10000: GREY, 30000: AMB, 90000: "#57534e"}
    X = lambda n: 70 + (n-1)*80
    Y = lambda c: 300 - (c-4)*36
    b = text(8, 18, "SIMULATED cost per order, USD (cheapest item range at each site count)", 12, MUTED)
    for c in (4, 6, 8, 10):
        b += path(f"M60 {Y(c)}H640", LINE, arrow=False) + text(50, Y(c)+4, f"{c}", 12, MUTED, "end")
    for od, col in cols.items():
        rows = m.simulate(od); pts = [(X(n), round(Y(m.best(rows, sites=n)["cost"]), 1), m.best(rows, sites=n)) for n in (1,2,3,4,6,8)]
        b += path("M" + "L".join(f"{x} {y}" for x, y, _ in pts), col, 2.5, arrow=False)
        low = min(pts, key=lambda q: q[2]["cost"])
        b += f'<circle cx="{low[0]}" cy="{low[1]}" r="6" fill="{col}" stroke="{WHITE}" stroke-width="2"/>'
        b += text(pts[-1][0]+10, pts[-1][1]+4, f"{od:,} orders a day", 12)
    for n in (1,2,3,4,6,8): b += text(X(n), 320, n, 12, MUTED, "middle")
    b += text(350, 342, "Number of same-day sites in the catchment. Dot: cheapest.", 12, MUTED, "middle")
    save("06_network", 760, 352, b, "Simulated cost per order by number of sites at three order densities")

# 7 tornado for placement
def tornado():
    rows = m.tornado("O1")[:8]; base = m.npv("O1", m.BASE)/1e6
    lo = min(min(a, c) for _,_,a,c in rows)/1e6; hi = max(max(a, c) for _,_,a,c in rows)/1e6
    X = lambda v: 320 + (v-lo)/(hi-lo)*340
    b = rect(16,8,12,12,GREY,rx=2) + text(34,19,"Input at low end",12) + rect(170,8,12,12,AMB,rx=2) + text(188,19,"Input at high end",12)
    for i, (label, k, a, c) in enumerate(rows):
        y = 34 + i*30
        b += text(8, y+14, label.replace("O1: ", "")[0].upper() + label.replace("O1: ", "")[1:], 12)
        for v, col in ((a/1e6, GREY), (c/1e6, AMB)):
            x0, x1 = sorted((X(base), X(v)))
            b += rect(round(x0,1), y+2, round(max(x1-x0,1),1), 17, col, rx=2)
            b += text(X(v) + (-5 if v < base else 5), y+15, f"{v:+.1f}", 11, anchor="end" if v < base else "start")
    h = 34 + 30*len(rows)
    b += path(f"M{X(base)} 28V{h}", INK, 1.2, arrow=False) + path(f"M{X(0)} 28V{h}", MUTED, 1, arrow=False, dash=True)
    b += text(X(base)+4, h+16, f"base {base:.1f}", 11) + text(X(0)-4, h+16, "zero", 11, MUTED, "end")
    b += text(8, h+38, "SIMULATED five-year NPV of placement (O1), USD million. Each input moved alone.", 12, MUTED)
    save("07_tornado", 720, h+48, b, "Tornado chart of simulated NPV for demand-based placement")

# 8 ranges
def ranges():
    names = {o[0]: o[1] for o in d.OPTIONS}
    stats = {o: m.monte_carlo(o) for o in m.INITIATIVES}
    X = lambda v: 300 + (v/1e6+4)*32
    b = text(8, 18, "SIMULATED five-year NPV, USD million: 80% range and median", 12, MUTED) + text(712, 18, "Chance of loss", 12, MUTED, "end")
    for i, o in enumerate(m.INITIATIVES):
        y = 34 + i*40; s = stats[o]
        b += text(8, y+16, {"O1":"Demand-based placement","O2":"Order consolidation","O7":"Ergonomics and peak labour"}[o], 13)
        b += rect(round(X(s["p10"]),1), y+6, round(X(s["p90"])-X(s["p10"]),1), 12, AMB if o == "O1" else GREY, rx=6)
        b += f'<circle cx="{X(s["p50"]):.1f}" cy="{y+12}" r="6" fill="{INK}" stroke="{WHITE}" stroke-width="2"/>'
        b += text(X(s["p10"])-6, y+16, f"{s['p10']/1e6:.1f}", 11, anchor="end") + text(X(s["p90"])+6, y+16, f"{s['p90']/1e6:.1f}", 11)
        b += text(712, y+16, "over 99%" if s["loss"] > .99 else f"{s['loss']:.0%}", 12, anchor="end")
    b += path(f"M{X(0)} 28V156", MUTED, 1, arrow=False, dash=True) + text(X(0), 172, "zero", 11, MUTED, "middle")
    save("08_ranges", 720, 182, b, "Range of simulated NPV for three initiatives")

# 9 roadmap
def roadmap():
    X = lambda mth: 230 + mth*13
    b = ""
    for name, a, c, *_ in d.ROADMAP:
        b += rect(X(a)+1, 8, (c-a)*13-2, 26, INK, rx=3)
        b += text(X((a+c)/2), 26, name.split(". ")[1] if c-a > 3 else name.split(". ")[0], 12, WHITE, "middle", True)
    for i, (name, a, c) in enumerate(d.WORKSTREAMS):
        y = 48 + i*32
        b += text(8, y+15, name, 13) + rect(X(a), y+3, (c-a)*13, 17, AMB if "placement" in name else GREY, rx=3)
    h = 48 + 32*len(d.WORKSTREAMS)
    for i, m_ in enumerate((3, 9, 18)):
        x = X(m_); b += path(f"M{x} 36V{h}", INK, 1, arrow=False, dash=True)
        b += f'<path d="M{x} {h}l7 7-7 7-7-7z" fill="{AMB}"/>' + text(x, h+29, f"Gate {i+1}", 12, INK, "middle")
    for mth in (0, 6, 12, 18, 24, 30, 36): b += text(X(mth), h+48, mth, 11, MUTED, "middle")
    b += text(8, h+48, "Month", 11, MUTED)
    save("09_roadmap", 720, h+58, b, "36-month roadmap with three gates")

# 10 KPI dashboard framework (no values: nothing has been measured)
def dashboard():
    groups = ["Cost", "Customer", "Resilience", "People and planet"]
    b = ""
    for gi, g in enumerate(groups):
        x = 8 + (gi % 2)*356; y0 = 8 + (gi // 2)*262
        b += rect(x, y0, 348, 30, INK) + text(x+12, y0+20, g, 14, WHITE, bold=True)
        for i, k in enumerate([k for k in d.KPI_FRAMEWORK if k[0] == g]):
            y = y0 + 38 + i*72
            b += rect(x, y, 348, 66, "#f7f6f3")
            b += text(x+12, y+20, k[1] if len(k[1]) <= 40 else "Click-to-door time (median, 90th)", 13, bold=True)
            b += text(x+12, y+38, f"{k[3]} · {k[4]}", 11, MUTED) + lines(x+12, y+55, "Target: " + k[6], 58, 11, AMB, lh=12)
    save("10_dashboard", 720, 532, b, "Operations scorecard: twelve measures in four groups, with targets; no values measured yet")

if __name__ == "__main__":
    import shutil
    quarterly(); tree(); process_map(); priority(); options(); network(); tornado(); ranges(); roadmap(); dashboard(); print("10 charts written")
