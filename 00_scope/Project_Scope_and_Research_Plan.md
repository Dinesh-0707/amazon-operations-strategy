# Amazon: Retail Operations and Supply Chain Strategy

**Improving efficiency, resilience and customer experience**

Scope and research plan. Dated 25 December 2026. See `01_evidence/Source_Checks.md` for what later evidence changed.

> Independent, outside-in analysis from public information. Not commissioned by or affiliated with Amazon. No access to Amazon sites, systems or confidential data.

## 1. Central question

How can Amazon strengthen the efficiency, resilience and sustainability of its retail fulfilment and supply-chain operations while keeping a competitive customer experience?

## 2. Problem statement

**How can Amazon keep scaling same-day and 30-minute delivery without giving back the cost-to-serve gains from regionalising its network?**

Amazon is not failing on this. It says cost to serve per unit is on track to fall for a fourth year. The problem is that the margin of improvement has become thin while the speed promise keeps getting harder.

| Quarter | Paid units, year on year | Shipping costs, year on year | Implied shipping cost per unit (my calculation) |
|---|---|---|---|
| Q2 2025 | +12% | +6% | −5.4% |
| Q3 2025 | +11% | +8% | −2.7% |
| Q4 2025 | +12% | +10% | −1.8% |
| Q1 2026 | +15% | +14% | −0.9% |
| Q2 2026 | +17% | +19% | **+1.7%** |
| Q3 2026 | +12% | +11% | −0.9% |

Source: Amazon Q3 2026 results release. The implied figure comes from rounded growth rates, so read it as a direction, not a precise value. Paid units are not parcels.

Why it matters:

- **Cost.** Shipping cost $102.7bn in 2025 and fulfilment cost $109.1bn (10-K).
- **External pressure.** In Q3 2026 Amazon reported fuel and line-haul inflation. Excluding it, shipping costs grew 8% against 12% for units.
- **Structure.** Reaching further on speed (30-minute micro-sites, rural delivery) spreads stock across more locations. Amazon's Same Day sites are not the issue: it calls them its lowest cost to serve. Amazon's own 10-K warns that failing to optimise inventory or staffing raises net shipping cost by lengthening distances and reducing units per shipment.
- **Mix.** Groceries and everyday essentials are about half of units. These are typically low-value items, so delivery cost weighs more on each one.
- **Customer.** Faster delivery sells, but two studies link it to more returns (sources 12 and 13).

**Working hypothesis, to be tested:** the next gains come less from more buildings or robots than from three disciplines: placing each item at the right tier of the network, consolidating orders into fewer parcels and trips, and preventing avoidable returns.

The analysis will try to disprove this. If capacity, labour or supplier risk turns out to matter more, the report will say so.

## 3. Starting facts

| Measure | Value | Source |
|---|---|---|
| Net sales, 2025 | $716.9bn (AWS $128.7bn) | 10-K |
| Inventories, end 2024 and end 2025 | $34.2bn and $38.3bn; $42.6bn at Sep 2026 | 10-K, Q3 release |
| Fulfilment cost / non-AWS net sales | 18.6% (2024), 18.5% (2025) | My calculation |
| Shipping cost / non-AWS net sales | 18.1% (2024), 17.5% (2025) | My calculation |
| Inventory turnover, 2025 | about 9.8x (Walmart FY2026 about 9.3x) | My calculation, proxy only |
| Third-party share of paid units | 61% (Q3 2026) | Q3 release |
| Same-day or overnight items to Prime members, Q3 2026 | over 1.5bn | Q3 release |
| Amazon Now coverage | over 450 towns and cities worldwide at Q3; over 300 in the US by December | Q3 release; trade press |

Cautions: fulfilment cost includes payment processing, physical stores and customer service. Turnover uses total cost of sales, which includes more than the cost of goods. Walmart's product mix and model differ. Both ratios are context, not a league table.

## 4. Process scope

**One order for an everyday essential, US retail, from supplier or seller to doorstep and back.**

1. Inbound receiving
2. Network placement (which region, which node)
3. Stow and storage
4. Order placement and delivery promise
5. Pick and pack
6. Sort and dispatch
7. Line haul and last mile
8. Returns: decision, collection, inspection, disposition

I will compare three routes through this process: a large fulfilment centre, a same-day site and an Amazon Now micro-site. The map will mark each step as **documented** (public evidence) or **assumed** (my reconstruction).

Out of scope: AWS, advertising, physical store operations, devices, and detailed analysis outside the US.

## 5. Analysis plan

| Workstream | Questions | Methods |
|---|---|---|
| A. Diagnosis | How does the model work, and where is the strain? | Value chain, network tiers, trend analysis of filings |
| B. Process | Where are the bottlenecks and risks? | Swimlane map, failure-mode scoring (severity, likelihood, detectability), root-cause tree |
| C. Performance | What can and cannot be measured from outside? | Each of the eight measures marked as reported, proxy or not disclosed |
| D. Strategy | Network, suppliers, inventory, capacity, last mile, robotics, emissions, disruption | Benchmarks against Walmart, Alibaba and JD.com; resilience scenarios |
| E. Options | Which 6–8 initiatives are worth doing? | Weighted scoring with sensitivity tests |
| F. Business case | What would the top 2–3 be worth? | Unit economics with ranges, break-even, tornado and scenario analysis |
| G. Implementation | How, who and how to know? | Phased roadmap with gates, responsibilities, KPI tree, risk register |

**Candidate initiatives** (not yet ranked): demand-based placement across tiers; order consolidation and delivery-day choice at checkout; tighter assortment for micro-sites; returns prevention and smarter disposition; supplier and seller inbound reliability; robotics deployment gates; ergonomics and peak labour planning; disruption playbooks.

**Business case basis.** I cost one **hypothetical metro same-day catchment** with stated assumptions, not the whole of Amazon. A company-wide figure would rest on unit volumes and costs Amazon does not publish. Every figure will be labelled **simulated**.

**Tools.** Excel with live formulas; a small Python simulation of node count against split shipments and safety stock; charts and process map as SVG. No Power BI: the KPI framework will be a static visual, since there is no real operational data to refresh.

## 6. KPI coverage

| Required measure | What public data allows |
|---|---|
| Order fulfilment time | Speed claims only; no distribution of click-to-door times |
| Inventory turnover | Proxy from filings |
| Delivery reliability | Not disclosed |
| Cost to serve | Direction stated by Amazon; level not disclosed (proxy from filings) |
| Returns rate | Not disclosed. Industry estimate: 19.3% of US online sales (NRF). Amazon's return allowances are an accounting figure, not a returns rate |
| Capacity utilisation | Not disclosed; reported floor space mixes fulfilment with data centres |
| Customer satisfaction | External index: ACSI online retail, Amazon 82 (2026 study), 83 the year before |
| Supply-chain resilience | Not disclosed; assessed through my scenarios |

## 7. Sources

Read directly unless marked.

1. Amazon Form 10-K, FY2025: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm>
2. Amazon Q3 2026 results release: <https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm>
3. Amazon, Q3 2026 call highlights: <https://www.aboutamazon.com/news/company-news/amazon-stores-growth-q3-2026-earnings>
4. Q3 2026 call transcript (third-party): <https://www.fool.com/earnings/call-transcripts/2026/10/30/amazon-amzn-q3-2026-earnings-call-transcript/>
5. Walmart Form 10-K, FY2026: <https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm>
6. Amazon 2025 Sustainability Report (search summary; to read): <https://sustainability.aboutamazon.com/2025-report>
7. Amazon shareholder letters, 2022 and 2023, on regionalisation (to read): <https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2023-letter-to-shareholders>
8. Alibaba FY2026 results (search summary; to read): <https://www.businesswire.com/news/home/20260512841182/en/Alibaba-Group-Announces-March-Quarter-2026-and-Fiscal-Year-2026-Results>
9. NRF and Happy Returns, 2025 Retail Returns Landscape (search summary; to read): <https://www.nrf.com/research/2025-retail-returns-landscape>
10. US Senate HELP Committee majority staff report on Amazon warehouse safety, December 2024, which Amazon disputes (to read): <https://www.help.senate.gov/imo/media/doc/amazon_investigation.pdf>
11. INFORMS paper on Amazon's regionalisation (abstract via search; authors and access to check): <https://pubsonline.informs.org/doi/pdf/10.1287/inte.2025.0295>
12. Masuch et al. (2024), delivery time and returns, *Journal of Retailing* 100(3), one fashion retailer (abstract only): <https://ideas.repec.org/a/eee/jouret/v100y2024i3p475-485.html>
13. Cui et al. (2024), delivery-speed promises, *M&SOM* 26(1) (abstract via search): <https://ideas.repec.org/a/inm/ormsom/v26y2024i1p233-251.html>

Still to find: supplier and disruption evidence (tariffs, carriers, weather), and last-mile and labour regulation.
