![Amazon Operations Strategy: efficiency, resilience and customer experience](docs/assets/banner.svg)

# Amazon Operations Strategy

**Improving efficiency, resilience and customer experience in retail fulfilment**

![Operations](https://img.shields.io/badge/Operations-0D1B2E?style=flat-square) ![Supply Chain](https://img.shields.io/badge/Supply%20Chain-0D1B2E?style=flat-square) ![Python](https://img.shields.io/badge/Python-0D1B2E?style=flat-square&logo=python&logoColor=22D3EE) ![Excel](https://img.shields.io/badge/Excel-0D1B2E?style=flat-square)

**[Read the web report](https://dinesh-0707.github.io/portfolio/amazon-operations-strategy/)** · [Report PDF](03_deliverables/Amazon_Operations_Strategy_Report.pdf) · [Executive deck](03_deliverables/Amazon_Operations_Executive_Deck.pptx) · [Evidence workbook](01_evidence/Amazon_Operations_Evidence.xlsx)

> Independent, outside-in analysis from public information (22 logged sources, to 25 December 2026). **Not commissioned by or affiliated with Amazon.** No access to Amazon sites, systems or confidential data. All business-case money figures are **simulated**.

| At a glance |  |
|---|---|
| **What it is** | An operations consulting report, executive deck, process and risk analysis, network simulation and business case. |
| **Why it matters** | Same-day and 30-minute delivery push Amazon into smaller baskets and thinner routes, where cost to serve is hardest to hold. |
| **Skills shown** | Process mapping, failure-mode analysis, options appraisal, simulation, business case, KPI and roadmap design. |
| **What was achieved** | A recommendation to pilot better stock placement before adding sites, with a stop rule. |

## Strategic context

Shipping costs grew more slowly than paid units in five of the last six quarters, so there is no cost crisis today. The question is how to keep scaling faster delivery without giving back the gains from regionalising the US network.

## Key findings

- Putting stock in the wrong region or tier ranked first of 14 failure modes. Only the top two hold up when the scores are changed.
- Of eight options, demand-based placement scored highest and order consolidation second, narrowly.
- In a **simulated** metro catchment, placement is worth about $1.2m over five years, but loses money in 42% of trials. It must remove at least 16% of extra parcels to break even.
- Consolidation adds little once placement is done, because both remove the same parcels.
- In the network model, denser demand supports more same-day sites.

![Option scores](02_report/charts/05_options.svg)

## Recommendation

**Fix placement before adding places.** Measure a baseline, then pilot demand-based placement against a holdout area. Test consolidation cheaply, fund ergonomics for safety rather than savings, and add sites only where order density pays for them.

## Implementation considerations

![Roadmap](02_report/charts/09_roadmap.svg)

The report sets out gates, responsibilities, a 12-measure KPI framework, risks and four disruption scenarios.

## Method

```mermaid
flowchart TD
  A[Facts and assumptions in one data file] --> B[Workbook with live formulas]
  A --> C[Risk scoring, simulation and business case]
  C --> D[Charts]
  B --> E[Report and deck]
  D --> E
  E --> F[Automated checks]
```

- **Single source:** `01_evidence/data.py` holds every fact (with source, period, label and status), assumption and score.
- **Labels:** [F] company fact, [X] independent evidence, [A] analysis, [R] recommendation, [S] simulated.
- **Automated checks:** 159 workbook checks recalculate formulas with an independent engine and compare them with Python. Further checks compare figures in the report and deck with the model.

## Deliverables

| Deliverable | Where |
|---|---|
| Consulting report (20 pages) | [`PDF`](03_deliverables/Amazon_Operations_Strategy_Report.pdf) and `.html` |
| Executive presentation (12 slides) | [`PowerPoint`](03_deliverables/Amazon_Operations_Executive_Deck.pptx) |
| Operations diagnosis | [`diagnosis.md`](02_report/diagnosis.md) |
| Supply-chain process map and bottleneck analysis | [`bottleneck_analysis.md`](02_report/bottleneck_analysis.md) |
| Options evaluation and illustrative business case | [`options_and_business_case.md`](02_report/options_and_business_case.md) |
| KPI framework, roadmap, responsibilities, risk register | Report Sections 10–13; workbook sheets |
| Evidence and source checks | [`Workbook`](01_evidence/Amazon_Operations_Evidence.xlsx), [`Source_Checks.md`](01_evidence/Source_Checks.md) |

## Business value

**Delivered:** a traceable line from public evidence to a testable pilot, with the conditions for stopping it. **Potential use:** a way to screen fulfilment initiatives. It has not been used by any company.

## Repository structure

```
00_scope/        scope and research plan
01_evidence/     data.py, model.py (simulation and business case), workbook builder and checks
02_report/       analysis documents, charts, report and deck builders, number checks
03_deliverables/ final report and deck
```

## Rebuild the deliverables

Python 3 with the packages in `requirements.txt`; Node with `pptxgenjs` (`npm install` in `02_report`); Google Chrome for the PDF.

```
python 01_evidence/check_workbook.py
python 02_report/make_charts.py && python 02_report/write_business_case.py
python 02_report/build_report.py && python 02_report/check_report_numbers.py
PPTX_SKILL=<folder with scripts/apply_theme.js> sh 02_report/build_deck.sh && python 02_report/check_deck.py
```

`build_deck.js` uses `scripts/apply_theme.js` to apply the deck's theme colours; point `PPTX_SKILL` at a folder that provides it.

## Limitations and assumptions

Amazon publishes no on-time rate, returns rate, cost per unit level, parcels per order or capacity utilisation. Process steps are partly reconstructed, and no bottleneck is measured. Scores, simulation parameters and business-case inputs are judgements. The network model ignores vehicle routing and site capacity. The Senate staff report on warehouse injuries (which Amazon disputes) and a paper on regionalisation could not be read at source.

## Skills demonstrated

- Operations diagnosis and supply-chain process mapping.
- Failure-mode analysis with sensitivity testing.
- Simulation and business case with break-even and ranges.
- Roadmap, KPI and risk design; executive communication.

## Author

**Dinesh Navaneethan**<br>
MSc Artificial Intelligence with Business Strategy — Aston University

[Portfolio](https://dinesh-0707.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/dineshnavaneethan/)
