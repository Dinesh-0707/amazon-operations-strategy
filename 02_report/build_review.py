"""Milestone review pack (HTML, then PDF with headless Chrome). Not the final report."""
import re, subprocess, sys
from pathlib import Path
import markdown

HERE = Path(__file__).parent
SETS = {"2": ("diagnosis.md", "bottleneck_analysis.md"), "3": ("options_and_business_case.md",)}
N = sys.argv[1] if len(sys.argv) > 1 else "3"
FILES = SETS[N]
body = "".join('<section>' + markdown.markdown((HERE / f).read_text(), extensions=["tables"]) + '</section>'
               for f in FILES)
body = re.sub(r'<img alt="([^"]*)" src="charts/([^"]+\.svg)" />',
              lambda m: (HERE / "charts" / m[2]).read_text(), body)
css = """@page{size:A4;margin:14mm}html{font-family:Arial,sans-serif;font-size:10.5pt;line-height:1.4;color:#191919}
section+section{break-before:page}h1{font-size:20pt}h2{font-size:14pt;break-after:avoid;margin-top:5mm}
table{border-collapse:collapse;width:100%;font-size:8.5pt;margin:3mm 0}th{background:#08090b;color:#fff;text-align:left}
th,td{border-bottom:1px solid #e6e6e6;padding:1.4mm;vertical-align:top}tr{break-inside:avoid}
blockquote{margin:3mm 0;padding:2mm 4mm;background:#fdf6e3}svg{display:block;max-width:100%;height:auto;max-height:165mm;margin:3mm auto;break-inside:avoid}"""
html = HERE / f"Milestone{N}_Review.html"
html.write_text(f"<!DOCTYPE html><meta charset='utf-8'><title>Milestone {N} review</title><style>{css}</style><body>{body}</body>")
pdf = HERE / f"Milestone{N}_Review.pdf"
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu",
                "--no-pdf-header-footer", f"--print-to-pdf={pdf}", html.as_uri()], check=True, capture_output=True)
html.unlink()
