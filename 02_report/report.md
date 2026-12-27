## Executive summary

**Amazon should protect its cost to serve by placing stock better before adding more places to put it.**

Amazon is not in cost trouble today: shipping costs grew more slowly than paid units in five of the last six quarters [F]. The risk lies ahead. The delivery promise is moving to 30-minute micro-sites, rural routes and low-value everyday items, where each parcel is harder to fill and each route harder to make dense [A].

**What I recommend** [R]

1. **Fix placement first**, as a pilot with a holdout area and a stop rule.
2. **Test delivery-day consolidation cheaply.** It overlaps with placement and only pays with a very small incentive.
3. **Invest in ergonomics and peak planning for safety**, not for savings.
4. **Add sites only where order density pays for them.**
5. **Hold four disruption playbooks** for peak, weather, fuel and delivery labour.

**The simulated business case** [S] covers one hypothetical metro same-day catchment, not Amazon.

| Initiative | Five-year value | Chance of loss | Decision |
|---|---|---|---|
| Demand-based placement | {{npv_O1}} | {{loss_O1}} | Pilot, then decide |
| Order consolidation | {{npv_O2}} | {{loss_O2}} | Test only |
| Ergonomics and peak labour | {{npv_O7}} | {{loss_O7}} | Fund as a safety duty |

**This is a modest, uncertain case, and it should be read that way.** Placement must remove at least {{be_split}} of extra parcels to break even. Only internal data can show whether that is achievable.

**What I expected, and what I found.** I expected placement, consolidation and returns to matter more than further buildings or robots. Placement does score highest. Consolidation adds little once placement is done, returns evidence does not concern Amazon, and automation scores low mainly on capital and lead time, not on lack of benefit. The hypothesis is only partly supported [A].

## 1. The question and how I answered it

> **How can Amazon keep scaling same-day and 30-minute delivery without giving back the cost-to-serve gains from regionalising its network?**

This answers the wider question of how to strengthen the efficiency, resilience and sustainability of retail fulfilment while keeping a competitive customer experience.

I read Amazon's filings, shareholder letters and sustainability report, competitor filings, and industry and academic sources. I then mapped one order from inbound stock to return, scored what can go wrong, compared eight options, simulated the number of sites, and built a business case. I had no access to Amazon sites, systems or staff.

| Label | Meaning |
|---|---|
| [F] | Company fact from a public source |
| [X] | Independent or third-party evidence |
| [A] | My analysis or judgement |
| [R] | My recommendation |
| [S] | Simulated figure from my own assumptions. Not Amazon data and not a forecast |

## 2. Amazon's retail operating model

Amazon reported net sales of $716.9bn in 2025, of which AWS was $128.7bn [F]. The retail side sells its own stock and hosts independent sellers, who accounted for 61% of paid units in the third quarter of 2026 [F].

| What customers get | What operations must do [A] |
|---|---|
| Wide selection | Place many items with uneven demand |
| Low prices | Deliver low-value items at very low cost |
| Speed | Hold stock close to the customer |
| Easy returns | Run a second journey and an inspection |

### 2.1 Network

In 2023 Amazon described moving its US network from one national pool to eight regions, and said US cost to serve per unit fell by more than $0.45 that year [F]. Regions shorten distances, but only if each holds the right stock [A].

| Tier | Role | Evidence |
|---|---|---|
| Large fulfilment centres | Widest range, deep storage | Process described for one Texas site [F] |
| Next-generation robotic centres | More automation | Processing time down by up to 25%, a company claim [F] |
| Same Day sites | Fast delivery near cities | Over 85 sites, top 90,000+ items, called the lowest cost to serve [F] |
| Amazon Now micro-sites | About 30 minutes | Over 300 US cities and towns [X] |
| Sortation centres, delivery stations | Group parcels by destination | Part of the published process [F] |

### 2.2 Delivery proposition

More than 1.5bn items reached Prime members the same day or overnight in the third quarter of 2026 [F]. Over $4bn is committed to expanding rural delivery [F]. Amazon publishes speed claims but no on-time rate or distribution of click-to-door times [A].

## 3. Performance and competitors

@@FIG01_quarterly|Shipping cost growth and paid unit growth, year on year [F]@@

Shipping costs grew faster than units only in the second quarter of 2026, which included Prime Day [F]. In the third quarter, management said they grew 8% excluding fuel and line-haul inflation, against 12% for units [F]. That implies an underlying cost per unit about 3.6% lower [A].

| Measure | What public data allows | Confidence |
|---|---|---|
| Order fulfilment time | Speed claims only | Low |
| Inventory turnover | About 9.8 times in 2025, a proxy [A] | Low to medium |
| Delivery reliability | Not disclosed | None |
| Cost to serve | Shipping 17.5% and fulfilment 18.5% of non-AWS sales, against 18.1% and 18.6% in 2024 [A] | Direction only |
| Returns rate | Not disclosed. Industry estimate 19.3% of US online sales [X] | None for Amazon |
| Capacity utilisation | Not disclosed | None |
| Customer satisfaction | ACSI online retail index 82, down from 83 [X] | Medium |
| Resilience | No published measure | Judgement only |

| Competitor | Observation | Lesson for Amazon [A] |
|---|---|---|
| Walmart | Inventory turnover about 9.3 times; 192 US distribution facilities besides its stores [F][A] | Stores give it delivery points near customers that Amazon must build |
| JD.com | Fulfilment cost rose from 6.1% to 6.7% of revenue; inventory days from 31.5 to 37.8 [F][A] | Owning logistics did not stop cost and stock days rising in 2025 |
| Alibaba | Quick commerce revenue up 47% [A] | Very fast delivery is now a contested market, not a niche |

The companies define costs differently and serve different markets, so these are context, not a ranking.

## 4. Process map

@@FIG03_process_map|One US everyday-essentials order. Dashed boxes are my reconstruction [A]@@

| Route | Range | Promise | Where it can break [A] |
|---|---|---|---|
| Large fulfilment centre | Millions of items | Next day or later | Distance; split orders |
| Same Day site | Top 90,000+ items | Same day or overnight | Item not held locally; peak sortation |
| Amazon Now micro-site | Thousands of items | About 30 minutes | Small baskets, low density, stock-outs |

## 5. Bottlenecks and operational risk

No bottleneck can be measured from outside, because station rates, queue times and arrival patterns are not public. The table says where to look.

| Step | What limits it [A] | What to measure |
|---|---|---|
{{table_steps}}

### 5.1 Failure scoring

I scored 14 failure modes from 1 to 5 for severity, likelihood and difficulty of detection, and multiplied the three. To test the ranking I moved every score by up to one point, 20,000 times.

@@FIG04_priority|Failure modes by priority number, with the share of trials in the top five [A]@@

- **Stock in the wrong region or tier** ranks first and stays in the top five most often.
- **Injury from high-pace work** ranks second on its severity. A Senate majority staff report alleges rates more than 30% above the industry average in 2023; Amazon disputes it, and I could not read the report itself [X].
- **Below those two, the order is not secure.**

### 5.2 What drives cost to serve

@@FIG02_driver_tree|Six drivers of cost per delivered unit, linked to failure modes [A]@@

The tree organises the questions. No public data says how much each branch contributes.

## 6. Supply-chain strategy

| Area | Position today | Recommendation [R] |
|---|---|---|
{{table_strategy}}

### 6.1 Sustainability

Emissions per shipped unit fell 7% in 2025, while upstream and downstream transport emissions rose 11.5% to 14.9 million tonnes [F][A]. Amazon reports 52,700 electric delivery vans and 2.4bn packages delivered by them [F]. The total footprint rose 16%, which includes the AWS build-out [F]. Fewer parcels and shorter trips help both cost and emissions, so placement should be tracked for both [R].

### 6.2 Resilience scenarios

Amazon's annual report names disasters, weather, labour and trade disputes, and limited shipping partners as risks [F]. In 2026 it added a 3.5% fuel and logistics surcharge for sellers [X]. A December 2026 labour board regional complaint alleges that Amazon jointly employs drivers at one Illinois station; it is an allegation, not a ruling [X].

| Scenario | Early trigger | Prepared response [R] |
|---|---|---|
{{table_scenarios}}

## 7. Improvement options

Eight options, named in the chart below, were scored on cost to serve (25%), customer experience (20%), resilience (20%), ease of delivery (15%), sustainability (10%) and safety (10%).

@@FIG05_options|Weighted score, with the share of random-weight trials in the top two [A]@@

Placement leads on the chosen weights and on cost-led, customer-led and equal weights. It is third when resilience is weighted most, behind disruption playbooks and ergonomics. That is why the playbooks sit in the roadmap although they were not costed.

## 8. How many sites, holding what

A seeded model of one catchment compares delivery distance, second parcels, safety stock and site space [S]. All its parameters are assumptions.

@@FIG06_network|Simulated cost per order by number of sites [S]@@

- Denser demand supports more sites. At 10,000 orders a day one site is cheapest; at 30,000, four; at 90,000, eight [S].
- Cutting the range pays only where space is expensive and demand is not dense. A single site holding half of 4,000 items would need a second parcel for 26% of orders [S].
- The model ignores vehicle routing, site capacity, inbound transport, demand correlation and stock-outs, so treat the direction as more useful than the numbers.

## 9. Business case

**Every figure in this section is simulated** [S]. One catchment, {{orders}} orders a day, {{parcels}} parcels per order, ${{cost_parcel}} delivery cost per parcel, over five years at a {{disc}} discount rate. Benefits reach 10% in year 1 (the pilot), 70% in year 2 and 100% from year 3. The workbook lists all assumptions with low and high values.

| Simulated, base case | Placement | Consolidation | Ergonomics |
|---|---|---|---|
| Full-year gross benefit | {{ben_O1}} | {{ben_O2}} | {{ben_O7}} |
| Annual running cost | {{run_O1}} | {{run_O2}} | {{run_O7}} |
| One-off cost | {{one_O1}} | {{one_O2}} | {{one_O7}} |
| Five-year value (NPV) | {{npv_O1}} | {{npv_O2}} | {{npv_O7}} |

@@FIG08_ranges|Simulated 80% range of value when each input varies across its range [S]@@

@@FIG07_tornado|What moves the placement result [S]@@

**Reading the case** [A]

- Placement breaks even if it removes {{be_split}} of extra parcels, against a base assumption of 20%.
- Adding consolidation after placement reduces value by {{o2_after}}. It adds value only with an incentive below ${{limit}} an order.
- Ergonomics still loses money if every modelled injury is prevented. The model does not price harm to people, legal risk or reputation.
- A slower start matters a great deal. Faster scaling would raise the placement value; a delayed pilot would lower it.

## 10. Implementation roadmap

@@FIG09_roadmap|Thirty-six months in four phases, with three gates [R]@@

| Phase | Work [R] | Gate to pass |
|---|---|---|
{{table_roadmap}}

**Peak rule.** Freeze process changes before November and compare pilot and holdout areas outside the peak.

## 11. Responsibilities

R does the work, A is accountable, C is consulted, I is informed [R].

| Activity | {{role_head}} |
|---|---|---|---|---|---|---|
{{table_raci}}

| Stakeholder | What they need from the programme [A] |
|---|---|
| Customers | The fast option stays; promises are kept |
| Site staff and drivers | Safe work rates, a say in design, stable shifts |
| Sellers | Clear inbound rules and fair notice of changes |
| Delivery partners and carriers | Forecast volumes and workable routes |
| Regulators and communities | Honest safety, labour and emissions reporting |
| Investors | Benefits shown against a holdout, not claimed |

## 12. KPI framework

No value is shown because none has been measured. Each target is relative to a baseline or a holdout area [R].

@@FIG10_dashboard|Operations scorecard: twelve measures in four groups [R]@@

| KPI | Definition | Owner |
|---|---|---|
{{table_kpis}}

## 13. Risks and mitigation

| Risk | Score | Mitigation | Trigger to act |
|---|---|---|---|
{{table_risks}}

Score is likelihood times impact, each from 1 to 5, in my judgement.

## Limitations and sources

- No internal Amazon data. Parcels per order, unit volumes by tier, cost per parcel and returns by category are unknown.
- Scores, simulation parameters and business-case inputs are my assumptions.
- The Senate report and a research paper on regionalisation could not be read. The paper's figures are not used.
- Two studies linking faster delivery to returns were read as abstracts, and neither concerns Amazon.
- Process detail rests partly on one company account of one Texas site from 2023.
- The network model is deliberately simple and has not been validated against real operations.

**What would change the recommendation:** internal data showing few split orders; a pilot below break-even; automation delivering its claimed cost gains at scale; or evidence that speed drives returns in Amazon's own categories.

<div class="refs" markdown="1">

{{sources}}

</div>
