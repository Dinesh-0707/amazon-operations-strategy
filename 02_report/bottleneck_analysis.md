# Process map and bottleneck analysis

**Amazon: Retail Operations and Supply Chain Strategy.** Evidence cut-off: 25 December 2026.

> Outside-in reconstruction from public information. **The limits, symptoms, scores and several steps are my assumptions, not Amazon data.** Source numbers (S01 and so on) refer to the evidence workbook.

## 1. Scope

One order for an everyday essential in the US, from inbound stock to return.

![Swimlane process map](charts/03_process_map.svg)

Solid boxes are steps Amazon describes publicly. Dashed boxes are my reconstruction.

## 2. Three delivery routes

| Route | Range | Promise | Strength | Where it can break | Basis |
|---|---|---|---|---|---|
| Large fulfilment centre | Very wide: millions of items | Next day or later, some same day | Selection and scale | Distance to customer; splits when stock sits elsewhere | Process documented for one site; speed mix assumed |
| Same Day site | Top 90,000+ items | Same day or overnight | Company calls it the lowest cost to serve | Item not stocked locally; peak sortation capacity | Range and cost claim documented; failure points assumed |
| Amazon Now micro-site | Thousands of items (reported) | About 30 minutes | Immediacy | Small baskets, low stop density, stock-outs | Coverage and range reported; economics assumed |

## 3. Where each step can choke

| Step | Basis | What limits it | Early symptom | Data I would request from Amazon |
|---|---|---|---|---|
| 1. Inbound receiving | Documented | Dock and receiving labour; quality of inbound shipments | Trailers waiting; stock received but not yet buyable | Dock-to-stock hours; share of inbound with defects |
| 2. Network placement | Assumed | Forecast accuracy; space in the right site | Long-distance and split shipments | Forecast error by SKU and region; share of orders filled from the home region |
| 3. Stow and storage | Documented | Stow labour and station rate; cube space | Stow backlog; items hard to retrieve | Stow rate; bin fill; recordable injury rate at stow |
| 4. Order and delivery promise | Assumed | Stock visibility and cut-off times | Missed promises; split orders | Parcels per order; promise hit rate |
| 5. Pick, pack and label | Documented | Pick and pack station rate at peak | Queues before pack; wrong box size | Units per labour hour; queue time; packaging per parcel |
| 6. Sort and dispatch | Documented | Sorter capacity and departure times | Missed trailer departures | Share of parcels missing planned departure |
| 7. Line haul and last mile | Documented | Drivers, vehicles, stop density, fuel | Lower drops per route; rising cost per parcel | Stops per route hour; first-attempt delivery rate; cost per parcel |
| 8. Returns | Documented | Inspection capacity and time to decision | Stock waiting for inspection; value lost | Returns rate by category and delivery speed; days to disposition; value recovered |

**No bottleneck is measured here.** Finding the true constraint needs station rates, queue times and arrival patterns, which are not public. This table says where to look and what to measure.

## 4. Failure scoring

Each failure mode is scored 1 to 5 on three scales. Priority number = severity × likelihood × how hard it is to detect.

| Scale | 1 | 3 | 5 |
|---|---|---|---|
| Severity | 1 = minor cost or delay | 3 = material cost or service loss | 5 = harm to people or network-wide failure |
| Likelihood | 1 = rare | 3 = occasional | 5 = continuous |
| Hard to detect | 1 = seen at once in routine data | 3 = seen with a lag | 5 = not seen until damage is done |

![Failure modes ranked](charts/04_priority.svg)

| ID | Failure mode | Effect | Sev. | Lik. | Det. | Priority | Sev. × lik. | In top five | Why (source) |
|---|---|---|---|---|---|---|---|---|---|
| B01 | Stock placed in the wrong region or tier | Longer distance, split shipments, missed speed promise | 4 | 4 | 3 | 48 | 16 | 71% | 10-K names inventory placement as a driver of net shipping cost (S01) |
| B06 | Injury from repetitive high-pace work | Harm to staff, absence, turnover, quota regulation | 5 | 3 | 3 | 45 | 15 | 59% | Senate majority staff allege above-industry injury rates; Amazon disputes this (S13) |
| B03 | Micro-site lacks an item in the basket | Second shipment, substitution or lost sale | 3 | 4 | 3 | 36 | 12 | 45% | A narrow range is inherent in a small site; frequency is not public (S17) |
| B12 | Severe weather closes sites or routes | Delays, rerouting | 3 | 4 | 3 | 36 | 12 | 44% | 10-K risk factor (S01) |
| B09 | Delivery labour dispute or employment ruling | Route disruption, higher delivery cost | 4 | 3 | 3 | 36 | 12 | 44% | Region 13 complaint, December 2026; an earlier case settled (S21, S22) |
| B07 | Faster promises raise avoidable returns | Extra handling and transport; lower recovery | 3 | 3 | 4 | 36 | 9 | 44% | Two studies in other settings; no Amazon data (S15, S16) |
| B05 | Peak-season capacity or staffing shortfall | Upgrades, split shipments, long-zone shipments | 4 | 4 | 2 | 32 | 16 | 37% | 10-K says these costs rise regularly in the holiday season (S01) |
| B02 | One order filled from several sites | Extra parcels and trips for the same revenue | 4 | 4 | 2 | 32 | 16 | 37% | 10-K: fewer units per shipment raises net shipping cost; visible in order data (S01) |
| B04 | Late or non-compliant inbound stock | Stock-outs, receiving rework | 3 | 3 | 3 | 27 | 9 | 24% | Sellers are 61% of units; few long-term supplier arrangements (S01, S02) |
| B14 | Trade measures disrupt imported supply | Availability gaps, higher cost | 3 | 3 | 3 | 27 | 9 | 23% | 10-K risk factor on tariffs and trade restrictions (S01) |
| B08 | Returned stock waits too long for a decision | Markdown, liquidation instead of resale | 3 | 3 | 3 | 27 | 9 | 23% | Process is documented; waiting time is not public (S19) |
| B13 | Automation or system failure at a large site | Sudden loss of throughput | 4 | 2 | 3 | 24 | 8 | 19% | Heavier automation concentrates dependency; no failure data public (S20) |
| B10 | Low drop density on rural routes | High cost per parcel | 3 | 4 | 2 | 24 | 12 | 19% | Over $4bn committed to rural expansion; density is lower by definition (S05) |
| B11 | Fuel and line-haul price shock | Cost rises faster than units | 4 | 4 | 1 | 16 | 16 | 11% | Seen in 2026: surcharge and Q3 statement (S03, S12) |

**How much to trust the ranking.** Multiplying judgement scores gives a false sense of precision. I therefore moved every score by minus one, zero or plus one at random, 20,000 times, and counted how often each mode stayed in the top five. Leaving detection out is a second test.

- **B01, stock placement,** is top or joint top on both measures and stays in the top five most often (71%).
- **B06, injury,** ranks second on priority (59%), driven by its severity score. Its evidence is disputed and not yet checked at source.
- **B02, B05 and B11** tie with B01 when detection is left out. They score lower overall because they show up quickly in routine data, not because they matter less.
- Below the top two, no ordering is secure. The options stage should not treat a 36 as meaningfully worse than a 45.

## 5. What this means for the options stage

1. Placement across tiers (B01) and one-order-one-parcel (B02, B03) go forward first.
2. Peak capacity and ergonomics (B05, B06) go forward as a test of the "not just placement" case.
3. Returns (B07, B08) go forward with low confidence until better evidence is found.
4. Fuel, weather and trade shocks (B11, B12, B14) belong in resilience playbooks, not efficiency projects.
