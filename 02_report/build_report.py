"""Fill report.md from data.py and model.py, then write 03_deliverables HTML and PDF. Run: python build_report.py"""
import html, re, subprocess, sys
from pathlib import Path
import markdown
HERE = Path(__file__).parent; ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "01_evidence"))
import data as d, model as m
OUT = ROOT / "03_deliverables"; OUT.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NAME = "Amazon_Operations_Strategy_Report"

row = lambda *c: "| " + " | ".join(str(x) for x in c) + " |"
usd = lambda x: "about zero" if abs(x) < 5e4 else f"{'-' if x < 0 else '+'}${abs(x)/1e6:.1f}m"
money = lambda x: f"${x/1e6:.1f}m"
V = {}
for o in m.INITIATIVES:
    b, run, one = m.annual(o, m.BASE); s = m.monte_carlo(o)
    V.update({f"ben_{o}": money(b), f"run_{o}": money(run), f"one_{o}": money(one), f"npv_{o}": usd(m.npv(o, m.BASE)),
              f"loss_{o}": "over 99%" if s["loss"] > .99 else f"{s['loss']:.0%}"})
V.update(be_split=f"{m.breakeven('O1', 'o1_split'):.0%}", limit=f"{m.incentive_limit_after_o1():.2f}",
  o2_after=money(m.npv("O1", m.BASE) - m.combined_npv()), orders=f"{m.BASE['orders_day']:,.0f}", parcels=f"{m.BASE['parcels_order']:.1f}",
  cost_parcel=f"{m.BASE['cost_parcel']:.2f}", disc=f"{m.BASE['disc']:.0%}",
  table_steps="\n".join(row(f"{s[0]}. {s[1]}", s[6], s[8]) for s in d.STEPS),
  table_strategy="\n".join(row(f"**{a}**", b, c) for a, b, c in d.STRATEGY),
  table_scenarios="\n".join(row(f"**{a}**", c, e) for a, b, c, e in d.SCENARIOS),
  table_options="\n".join(row(f"**{o[1]}**", o[2]) for o in d.OPTIONS),
  table_roadmap="\n".join(row(f"**{p}**, months {a} to {b}", w, g) for p, a, b, w, g in d.ROADMAP),
  role_head=" | ".join(d.ROLES), table_raci="\n".join(row(*r) for r in d.RACI),
  table_kpis="\n".join(row(k[1], k[2], k[5]) for k in d.KPI_FRAMEWORK),
  table_risks="\n".join(row(r[0], r[1]*r[2], r[4], r[5]) for r in sorted(d.RISKS, key=lambda r: -r[1]*r[2])),
  sources="\n".join(f"{i}. [{s[1]}]({s[5]}), {s[2]}, {s[4]}" for i, s in enumerate((s for s in d.SOURCES if s[0] != "S14"), 1)).replace("(news report)", "(news report; not read, search summary only)"))

md = re.sub(r"\{\{(\w+)\}\}", lambda x: V[x.group(1)], (HERE / "report.md").read_text())
FIGS = {}
def fig(x):
    n = len(FIGS) + 1
    svg = (HERE / "charts" / f"{x.group(1)}.svg").read_text()
    svg = svg.replace('id="a"', f'id="a{n}"').replace("url(#a)", f"url(#a{n})")
    cap = re.sub(r"\[([FXARS])\]", r"@\1@", x.group(2))
    FIGS[f"FIGURE{n}X"] = f'<figure class="chart c{x.group(1)[:2]}">{svg}<figcaption><b>Figure {n}.</b> {html.escape(cap)}</figcaption></figure>'
    return f"\n\nFIGURE{n}X\n\n"
md = re.sub(r"@@FIG(\w+)\|(.*?)@@", fig, md)
body = markdown.markdown(md, extensions=["tables", "sane_lists", "md_in_html"])
for k, v in FIGS.items(): body = body.replace(f"<p>{k}</p>", v)
body = re.sub(r"@([FXARS])@", r"[\1]", body)
body = re.sub(r"\[([FXARS])\]", r'<span class="tag">\1</span>', body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>").replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
for h in ("Executive summary", "1. The question"): body = body.replace(f"<h2>{h}", f'<h2 class="newpage">{h}')
assert "{{" not in body and "FIGURE" not in body and "@@" not in body
toc = "".join(f"<li>{t}</li>" for t in re.findall(r"<h2[^>]*>(.*?)</h2>", body))
T = "Amazon: Retail Operations and Supply Chain Strategy"
css = (HERE / "report.css").read_text() + "figure.chart svg{max-width:86%;margin:0 auto}figure.chart.c03 svg{max-height:165mm}figure.chart.c04 svg,figure.chart.c10 svg,figure.chart.c02 svg{max-height:118mm}.toc li{padding:1.1mm 0;font-size:13pt}td{padding:1.1mm 1.5mm}figure.chart{margin:2mm 0 3mm}h2{margin:7mm 0 3mm}"
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{T}</title><style>{css}</style></head><body>
<section class="cover"><h1>{T}</h1><p class="sub">Improving Efficiency, Resilience and Customer Experience</p><div class="meta"><div><span>Prepared by</span>Dinesh Navaneethan</div></div></section>
<section class="toc"><h2 class="nonum">Contents</h2><ol>{toc}</ol></section>
<main><h2 class="nonum">About this report</h2>
<p>This is an independent portfolio project built from public information to {d.CUTOFF}. It was not commissioned by Amazon and has no connection to the company. <strong>Nothing here implies that Amazon has adopted any of these recommendations.</strong> All business-case money figures are simulated. It is not investment advice.</p>
{body}</main></body></html>"""
(OUT / f"{NAME}.html").write_text(page)
pdf = OUT / f"{NAME}.pdf"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", (OUT / f"{NAME}.html").as_uri()], check=True, capture_output=True, timeout=180)
from pypdf import PdfReader
print(pdf.name, len(PdfReader(pdf).pages), "pages")
