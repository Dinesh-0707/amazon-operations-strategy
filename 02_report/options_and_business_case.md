# Options and illustrative business case

**Amazon: Retail Operations and Supply Chain Strategy.** Evidence cut-off: 25 December 2026.

> **Every money figure here is SIMULATED.** It describes one hypothetical metro same-day catchment built from my assumptions. It is not Amazon data, Amazon's results or a saving Amazon has achieved. The simulation and scores are analytical tools, not measurements.

## 1. Answer first

- **Do placement first (O1), behind a pilot gate.** It has the highest score and a simulated five-year NPV of $1.2m on base assumptions. The risk is real: 42% of trials lose money.
- **Treat consolidation (O2) as a cheap test, not a programme.** Alone it is roughly break-even. Added after placement it subtracts $0.5m, because both remove the same extra parcels. It adds value only if the incentive stays below $0.09 an order.
- **Do not justify ergonomics (O7) on savings.** It loses $2.3m on these assumptions. Its case is staff safety and peak reliability.
- **Let density decide the number of sites.** In the simulation the cheapest network has more sites only where orders are dense enough to pay for them.

## 2. Options considered

| Option | What it is | Acts on | Why scored this way |
|---|---|---|---|
| O1 Demand-based placement across tiers | Forecast by item and area; rebalance stock between region, same-day and micro-site | B01, B02 | Acts on the top-ranked failure mode; needs data and planning change |
| O2 Order consolidation and delivery-day choice | Offer one-parcel or set-day delivery at checkout | B02 | Cheap to launch; asks the customer to give up some speed |
| O3 Tighter micro-site assortment | Stock the items that complete baskets, review weekly | B03 | Fewer second shipments; limited to one tier |
| O4 Returns prevention and faster disposition | Better product information; decide each return sooner | B07, B08 | Evidence linking speed to returns comes from other retailers |
| O5 Supplier and seller inbound reliability | Inbound scorecards, appointment discipline, dual sourcing | B04, B14 | Protects availability; depends on seller behaviour |
| O6 Gated robotics deployment | Expand automation only where pilot targets are met | B13 | Large claimed gains, high capital and long lead time |
| O7 Ergonomics and peak labour planning | Job rotation, rate design, earlier peak hiring | B05, B06 | Main case is safety and peak reliability |
| O8 Disruption playbooks | Pre-agreed triggers for weather, fuel, labour and trade shocks | B09, B11, B12 | Cheap insurance; benefit seen only when something goes wrong |

## 3. Weighted scoring

Weights: Cost to serve 25%, Customer experience 20%, Resilience 20%, Sustainability 10%, Safety and people 10%, Ease of delivery 15%. Scores are 1 (weak) to 5 (strong). "Ease of delivery" scores higher when an option is cheaper and quicker.

| Option | Cost | Customer | Resilience | Sustainability | Safety | Ease | Score | In top two |
|---|---|---|---|---|---|---|---|---|
| O1 Demand-based placement across tiers | 5 | 4 | 3 | 4 | 1 | 3 | 3.60 | 56% |
| O2 Order consolidation and delivery-day choice | 4 | 2 | 2 | 4 | 2 | 5 | 3.15 | 40% |
| O8 Disruption playbooks | 1 | 3 | 5 | 1 | 3 | 4 | 2.85 | 26% |
| O3 Tighter micro-site assortment | 3 | 4 | 2 | 2 | 1 | 4 | 2.85 | 14% |
| O7 Ergonomics and peak labour planning | 2 | 2 | 4 | 1 | 5 | 3 | 2.75 | 24% |
| O6 Gated robotics deployment | 4 | 3 | 2 | 2 | 4 | 1 | 2.75 | 18% |
| O5 Supplier and seller inbound reliability | 2 | 3 | 4 | 2 | 2 | 3 | 2.75 | 10% |
| O4 Returns prevention and faster disposition | 3 | 3 | 2 | 4 | 1 | 3 | 2.70 | 13% |

![Option scores](charts/05_options.svg)

"In top two" comes from 20,000 trials with random weights and every score moved by up to one point.

| Weighting | First | Second | Third |
|---|---|---|---|
| Cost-led | O1 Demand-based placement across tiers | O2 Order consolidation and delivery-day choice | O3 Tighter micro-site assortment |
| Customer-led | O1 Demand-based placement across tiers | O3 Tighter micro-site assortment | O8 Disruption playbooks |
| Resilience-led | O8 Disruption playbooks | O7 Ergonomics and peak labour planning | O1 Demand-based placement across tiers |
| Equal weights | O1 Demand-based placement across tiers | O2 Order consolidation and delivery-day choice | O7 Ergonomics and peak labour planning |

**Reading.** Placement leads and consolidation is second on the chosen weights. Placement also leads under cost-led, customer-led and equal weights, but is third when resilience is weighted most. Neither result is certain: placement is in the top two in only 56% of random trials. The other six are too close to order. I carried **O1 and O2** into the business case, plus **O7** as the test of the diagnosis question: whether something other than placement matters as much.

## 4. Network simulation: how many sites, holding what

A seeded model of one catchment: 4,000 items with uneven demand, baskets of varying size, sites placed to shorten distance, safety stock for a 2.05 standard-deviation service level. Cost per order covers delivery distance, second parcels, safety-stock holding and site space. **All parameters are assumed** and listed in `model.py`.

![Simulated cost per order by number of sites](charts/06_network.svg)

Space cost per stocked item per site per day is the least knowable assumption, so it is varied sixteen-fold:

| Space cost | 10,000 orders a day | 30,000 | 90,000 |
|---|---|---|---|
| $0.50 | 2 sites, 4,000 items | 4 sites, 4,000 items | 8 sites, 4,000 items |
| $1.50 | 1 site, 4,000 items | 4 sites, 4,000 items | 8 sites, 4,000 items |
| $4.00 | 1 site, 3,000 items | 2 sites, 4,000 items | 4 sites, 4,000 items |
| $8.00 | 2 sites, 500 items | 4 sites, 500 items | 4 sites, 4,000 items |

Second-parcel rate when a single site carries only part of the range:

| Items stocked | Orders needing a second parcel |
|---|---|
| 500 of 4,000 | 59% |
| 1,000 of 4,000 | 45% |
| 2,000 of 4,000 | 26% |
| 3,000 of 4,000 | 11% |
| 4,000 of 4,000 | 0% |

**What holds across these runs**

- At any given space cost, denser demand supports at least as many sites.
- Cutting the range only pays where space is expensive and demand is not dense, and then second parcels rise sharply.
- Safety stock grows with the square root of the number of sites, a textbook result the model reproduces.

**What the model leaves out:** vehicle routing, site capacity limits, inbound transport to each site, demand correlation and stock-outs at stocked items. These could move the answer either way and have not been tested.

## 5. Business case (SIMULATED)

**Basis.** (The ramp follows the roadmap: a pilot in year 1, scale-up to month 18.) Five years, benefits ramping 10%, 70%, 100%, 100%, 100%, one-off cost at the start, running cost every year, no tax or terminal value.

| Assumption | Low | Base | High |
|---|---|---|---|
| Orders per day in the catchment | 20,000 | 30,000 | 45,000 |
| Parcels per order today | 1.15 | 1.30 | 1.45 |
| Delivery cost per parcel | $3.00 | $4.00 | $5.50 |
| Share of delivery cost saved when a parcel is avoided | 40% | 60% | 80% |
| Pick, pack and packaging cost per parcel | $0.60 | $0.90 | $1.30 |
| Discount rate | 8% | 10% | 13% |
| O1: share of extra parcels removed | 8% | 20% | 30% |
| O1: saving in delivery cost from shorter distance | 0% | 2% | 4% |
| O1: extra stock held | $1.5m | $3.0m | $6.0m |
| O1: annual holding cost of stock | 15% | 20% | 28% |
| O1: one-off cost | $1.5m | $2.5m | $4.0m |
| O1: annual running cost | $500,000 | $800,000 | $1.2m |
| O2: share of orders choosing consolidation | 8% | 15% | 25% |
| O2: parcels saved per consolidated order | 0.08 | 0.15 | 0.25 |
| O2: incentive per consolidated order | $0.00 | $0.20 | $0.50 |
| O2: one-off cost | $300,000 | $600,000 | $1.0m |
| O2: annual running cost | $100,000 | $200,000 | $350,000 |
| O7: site staff in the catchment | 700 | 900 | 1,200 |
| O7: recordable injuries per 100 staff a year | 4.00 | 6.00 | 8.00 |
| O7: cost per recordable injury | $8,000 | $15,000 | $30,000 |
| O7: fall in injuries | 5% | 15% | 30% |
| O7: fall in annual staff turnover, points of staff | 1% | 5% | 10% |
| O7: cost to replace one person | $2,000 | $3,500 | $5,000 |
| O7: one-off cost | $800,000 | $1.2m | $2.0m |
| O7: annual running cost | $300,000 | $500,000 | $800,000 |

A saved parcel avoids only part of its delivery cost, because routes and vehicles do not shrink one parcel at a time. That is the "share saved" assumption.

| Base case | Placement (O1) | Consolidation (O2) | Ergonomics (O7) |
|---|---|---|---|
| Full-year gross benefit | $3.3m | $0.5m | $0.3m |
| Annual running cost, including stock holding | $1.4m | $0.2m | $0.5m |
| One-off cost | $2.5m | $0.6m | $1.2m |
| Five-year NPV | $1.2m | -$0.0m | -$2.3m |
| All inputs unfavourable together | -$13.7m | -$2.7m | -$4.8m |
| All inputs favourable together | $47.5m | $16.3m | $2.3m |

The last two rows are outer bounds: everything going wrong, or right, at once is very unlikely. The range below is a better guide.

![Range of simulated NPV](charts/08_ranges.svg)

The ranges draw each input independently from its low-base-high range. Real inputs move together, so true spread is probably wider.

### What the placement case depends on

![Tornado chart](charts/07_tornado.svg)

- **Break-even:** placement must remove at least 16% of extra parcels (base 20%), other things equal.
- Order volume, parcels per order, share removed and distance saving matter most. Amazon could measure all four; I cannot.

### Consolidation

- Break-even incentive on its own: $0.19 an order, against a base of $0.20. At the base incentive it does not quite pay.
- After placement, the limit falls to $0.09. With no incentive it would add $0.4m, **but take-up would probably be lower without one**, which this model does not capture.

### Ergonomics

- Even preventing every injury in the model would not quite break even (other inputs at base), so injury savings cannot carry the case.
- The business case does not price pain, long-term harm or legal and reputational risk. It should not be read as a reason to do nothing.

## 6. Implementation requirements and risks

| Initiative | What it needs | Operational risks | How to contain them |
|---|---|---|---|
| Demand-based placement across tiers | Item-by-area demand forecast; transfer capacity; planners who own tier rules | Forecast error moves stock the wrong way; extra stock ties up cash | Pilot one category; weekly in-stock and split-rate review; stop rule |
| Order consolidation and delivery-day choice | Checkout change; promise logic; incentive budget | Customers dislike slower options; incentive paid to people who would have waited anyway | A/B test with a holdout group; cap the incentive; watch conversion |
| Ergonomics and peak labour planning | Ergonomics assessment; rotation rules; earlier peak recruitment | Throughput dips while rates change; benefits hard to attribute | Baseline injury and turnover first; phase by site; involve staff |

## 7. What would change the recommendation

- Internal data showing that few orders are split today: placement then has little to remove.
- A pilot removing fewer than 16% of extra parcels: stop.
- Automation reaching its claimed cost gains at scale: revisit O6, which is scored low here mainly on capital and lead time.
- Verified evidence that speed raises returns for Amazon's categories: O4 would move up.
