"""All evidence for the Amazon operations case. One source of truth: the workbook, charts,
report and deck read from here. Labels: F company fact, X independent evidence, A analysis."""

CUTOFF = "25 December 2026"
P = "Read - primary filing or company page"
T = "Read - third party"
S = "Search summary only - verify before quoting"

# id, title, publisher, type, date, url
SOURCES = [
 ("S01","Form 10-K for FY2025","Amazon","Company filing","2026-02","https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm"),
 ("S02","Third quarter 2026 results release (Exhibit 99.1)","Amazon","Company filing","2026-10-29","https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm"),
 ("S03","Q3 2026 earnings call transcript","Motley Fool","Transcript","2026-10-30","https://www.fool.com/earnings/call-transcripts/2026/10/30/amazon-amzn-q3-2026-earnings-call-transcript/"),
 ("S04","2023 letter to shareholders","Amazon","Company","2024-04","https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2023-letter-to-shareholders"),
 ("S05","2025 letter to shareholders","Amazon","Company","2026-04-09","https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders"),
 ("S06","2025 Amazon Sustainability Report","Amazon","Company report","2026","https://sustainability.aboutamazon.com/2025-amazon-sustainability-report.pdf"),
 ("S07","Form 10-K for FY2026 (year to 31 January 2026)","Walmart","Competitor filing","2026-03-13","https://www.sec.gov/Archives/edgar/data/104169/000010416926000055/wmt-20260131.htm"),
 ("S08","Form 20-F for FY2025","JD.com","Competitor filing","2026","https://www.sec.gov/Archives/edgar/data/1549802/000119312526157870/d53690d20f.htm"),
 ("S09","March quarter and FY2026 results announcement","Alibaba","Competitor filing","2026-05","https://www.sec.gov/Archives/edgar/data/0001577552/000110465926060224/tm2614494d1_ex99-1.htm"),
 ("S10","ACSI Retail and Consumer Shipping Study 2026","American Customer Satisfaction Index","Index","2026-01-27","https://theacsi.com/wp-content/uploads/2026/01/26jan_Retail-Shipping-Study-Final.pdf"),
 ("S11","2025 Retail Returns Landscape","National Retail Federation and Happy Returns","Industry research","2025-10-15","https://www.nrf.com/research/2025-retail-returns-landscape"),
 ("S12","Amazon to apply 3.5% fuel and logistics surcharge","Supply Chain Dive","Trade press","2026-04","https://www.supplychaindive.com/news/amazon-fba-2026-fuel-surcharge-increase/816462/"),
 ("S13","Senate probe of Amazon warehouse injuries (news report)","NPR","Press","2024-12-16","https://www.npr.org/2024/12/16/nx-s1-5230240/amazon-injury-warehouse-senate-investigation"),
 ("S14","Paper on Amazon's regionalised network (INFORMS)","INFORMS","Academic","2026 (to verify)","https://pubsonline.informs.org/doi/pdf/10.1287/inte.2025.0295"),
 ("S15","Masuch et al., 'The faster, the better?', Journal of Retailing 100(3)","Elsevier","Academic","2024","https://ideas.repec.org/a/eee/jouret/v100y2024i3p475-485.html"),
 ("S16","Cui et al., 'Sooner or Later?', M&SOM 26(1)","INFORMS","Academic","2024","https://ideas.repec.org/a/inm/ormsom/v26y2024i1p233-251.html"),
 ("S17","Amazon Now expands to more than 300 US cities and towns","Retail Dive","Trade press","2026-12","https://www.retaildive.com/news/amazon-expands-rapid-thirty-minute-delivery-hundreds-markets/877359/"),

 ("S18","Fulfilment centre photo tour (one Texas site)","Amazon","Company","2023-04-26","https://www.aboutamazon.com/news/operations/amazon-fulfillment-center-photo-tour"),
 ("S19","What happens to Amazon returns","Amazon","Company","2026-02-20","https://www.aboutamazon.com/news/retail/what-happens-to-amazon-returns"),
 ("S20","Next generation of fulfilment centres (Shreveport)","Amazon","Company","2024-10-09","https://www.aboutamazon.com/news/operations/amazon-fulfillment-center-robotics-ai"),
 ("S21","NLRB complaint on delivery drivers at Skokie (union release)","International Brotherhood of Teamsters","Union release","2026-12-21","https://teamster.org/2026/12/nlrb-amazon-is-employer-of-dsp-drivers-must-bargain-with-teamsters-union/"),
 ("S22","Amazon and NLRB joint-employer settlement","FreightWaves","Trade press","2026-06-03","https://www.freightwaves.com/news/amazon-scores-big-win-at-nlrb-over-whether-its-a-joint-employer-with-dsps"),
]

# id, topic, fact, period, value, unit, label, source, status, note
def _f(i, topic, fact, period, value, unit, src, status=P, note="", label="F"):
    return (i, topic, fact, period, value, unit, label, src, status, note)

FACTS = [
 _f("F01","Scale","Net sales","FY2025",716924,"USD m","S01"),
 _f("F02","Scale","Net sales","FY2024",637959,"USD m","S01"),
 _f("F03","Scale","AWS net sales","FY2025",128725,"USD m","S01"),
 _f("F04","Scale","AWS net sales","FY2024",107556,"USD m","S01"),
 _f("F05","Cost","Cost of sales","FY2025",356414,"USD m","S01"),
 _f("F06","Cost","Fulfilment expense","FY2025",109074,"USD m","S01",note="Includes payment processing, physical stores, customer service"),
 _f("F07","Cost","Fulfilment expense","FY2024",98505,"USD m","S01"),
 _f("F08","Cost","Shipping costs","FY2025",102700,"USD m","S01",note="Reported to one decimal in billions"),
 _f("F09","Cost","Shipping costs","FY2024",95800,"USD m","S01"),
 _f("F10","Inventory","Inventories","31 Dec 2025",38325,"USD m","S01"),
 _f("F11","Inventory","Inventories","31 Dec 2024",34214,"USD m","S01"),
 _f("F12","Inventory","Inventories","30 Sep 2026",42632,"USD m","S02"),
 _f("F13","Inventory","Inventory valuation allowance","31 Dec 2025",3300,"USD m","S01"),
 _f("F14","Returns","Additions to return allowance","FY2025",5800,"USD m","S01",note="Accounting estimate, not a returns rate"),
 _f("F15","Workforce","Employees, full and part time","31 Dec 2025",1576000,"people","S01"),
 _f("F16","Quarterly","Shipping costs","Q2 2025",23370,"USD m","S02"),
 _f("F17","Quarterly","Shipping costs","Q3 2025",25384,"USD m","S02"),
 _f("F18","Quarterly","Shipping costs","Q4 2025",31492,"USD m","S02"),
 _f("F19","Quarterly","Shipping costs","Q1 2026",25709,"USD m","S02"),
 _f("F20","Quarterly","Shipping costs","Q2 2026",27873,"USD m","S02"),
 _f("F21","Quarterly","Shipping costs","Q3 2026",28295,"USD m","S02"),
 _f("F22","Quarterly","Shipping cost growth, year on year","Q2 2025",0.06,"%","S02"),
 _f("F23","Quarterly","Shipping cost growth, year on year","Q3 2025",0.08,"%","S02"),
 _f("F24","Quarterly","Shipping cost growth, year on year","Q4 2025",0.10,"%","S02"),
 _f("F25","Quarterly","Shipping cost growth, year on year","Q1 2026",0.14,"%","S02"),
 _f("F26","Quarterly","Shipping cost growth, year on year","Q2 2026",0.19,"%","S02",note="Prime Day fell in June 2026"),
 _f("F27","Quarterly","Shipping cost growth, year on year","Q3 2026",0.11,"%","S02"),
 _f("F28","Quarterly","Paid unit growth, year on year","Q2 2025",0.12,"%","S02"),
 _f("F29","Quarterly","Paid unit growth, year on year","Q3 2025",0.11,"%","S02"),
 _f("F30","Quarterly","Paid unit growth, year on year","Q4 2025",0.12,"%","S02"),
 _f("F31","Quarterly","Paid unit growth, year on year","Q1 2026",0.15,"%","S02"),
 _f("F32","Quarterly","Paid unit growth, year on year","Q2 2026",0.17,"%","S02"),
 _f("F33","Quarterly","Paid unit growth, year on year","Q3 2026",0.12,"%","S02"),
 _f("F34","Quarterly","Third-party seller share of paid units","Q3 2026",0.61,"%","S02"),
 _f("F35","Quarterly","Shipping cost growth excluding fuel and line-haul inflation","Q3 2026",0.08,"%","S03",T,"Management statement"),
 _f("F36","Delivery","Items delivered to Prime members same day or overnight","Q3 2026",1.5e9,"items","S02",note="'More than'"),
 _f("F37","Delivery","US cost to serve per unit, reduction","2023 vs 2022",0.45,"USD","S04",note="'More than'"),
 _f("F38","Network","US regions after regionalisation","2023",8,"regions","S04"),
 _f("F39","Network","Same Day Fulfillment Centres in the US","Apr 2026",85,"sites","S05",note="'Over'"),
 _f("F40","Network","Top SKUs carried by Same Day sites","Apr 2026",90000,"SKUs","S05"),
 _f("F41","Network","Robots operating in fulfilment centres","Apr 2026",1000000,"robots","S05",note="'Over'"),
 _f("F42","Network","Committed to rural delivery network expansion","Apr 2026",4000,"USD m","S05",note="'Over'"),
 _f("F43","Delivery","Amazon Now coverage, US cities and towns","Dec 2026",300,"places","S17",T,"'More than', across 18 states"),
 _f("F44","Emissions","Carbon footprint","2025",80.85,"MtCO2e","S06"),
 _f("F45","Emissions","Carbon footprint","2024",69.55,"MtCO2e","S06"),
 _f("F46","Emissions","Upstream transport and distribution (Scope 3)","2025",10.87,"MtCO2e","S06"),
 _f("F47","Emissions","Upstream transport and distribution (Scope 3)","2024",9.61,"MtCO2e","S06"),
 _f("F48","Emissions","Downstream transport and distribution (Scope 3)","2025",4.01,"MtCO2e","S06"),
 _f("F49","Emissions","Downstream transport and distribution (Scope 3)","2024",3.73,"MtCO2e","S06"),
 _f("F50","Emissions","Change in emissions per shipped unit","2025 vs 2024",-0.07,"%","S06"),
 _f("F51","Emissions","Electric delivery vans deployed","2025",52700,"vans","S06"),
 _f("F52","Emissions","Packages delivered by electric vans","2025",2.4e9,"packages","S06"),
 _f("F53","Packaging","Shipments without added Amazon packaging","2025",0.11,"%","S06"),
 _f("F54","Suppliers","Top suppliers with decarbonisation plans","2025",0.62,"%","S06"),
 _f("F55","Walmart","Net sales","FY2026",706413,"USD m","S07"),
 _f("F56","Walmart","Cost of sales","FY2026",535395,"USD m","S07"),
 _f("F57","Walmart","Inventories","31 Jan 2026",58851,"USD m","S07"),
 _f("F58","Walmart","Inventories","31 Jan 2025",56435,"USD m","S07"),
 _f("F59","Walmart","US distribution facilities","FY2026",192,"sites","S07"),
 _f("F60","JD.com","Net revenues","FY2025",1309085,"RMB m","S08"),
 _f("F61","JD.com","Net revenues","FY2024",1158819,"RMB m","S08"),
 _f("F62","JD.com","Fulfilment expense","FY2025",88176,"RMB m","S08"),
 _f("F63","JD.com","Fulfilment expense","FY2024",70426,"RMB m","S08"),
 _f("F64","JD.com","Inventory turnover days","FY2025",37.8,"days","S08",note="JD's own definition, retail business"),
 _f("F65","JD.com","Inventory turnover days","FY2024",31.5,"days","S08"),
 _f("F66","Alibaba","Revenue","FY2026",1023670,"RMB m","S09"),
 _f("F67","Alibaba","Quick commerce revenue","FY2026",78520,"RMB m","S09"),
 _f("F68","Alibaba","Quick commerce revenue","FY2025",53588,"RMB m","S09"),
 _f("F69","Customer","ACSI online retail score, Amazon","2026 study",82,"0-100","S10",T),
 _f("F70","Customer","ACSI online retail score, Amazon","2025 study",83,"0-100","S10",T),
 _f("F71","Customer","ACSI online retail score, Walmart","2026 study",77,"0-100","S10",T),
 _f("F72","Customer","ACSI online retail score, Walmart","2025 study",75,"0-100","S10",T),
 _f("F73","Returns","Share of US online sales expected to be returned (industry)","2025",0.193,"%","S11",T,"Retailer estimate, all retailers","X"),
 _f("F74","Returns","Share of returns that are fraudulent (industry)","2025",0.09,"%","S11",T,"","X"),
 _f("F75","Disruption","Fuel and logistics surcharge on seller fulfilment fees","Apr 2026",0.035,"%","S12",T,"US and Canada, from 17 April 2026","X"),
 _f("F76","Workforce","Warehouse injuries above industry average (Senate majority staff)","2023",0.30,"%","S13",S,"Amazon disputes the finding","X"),
 _f("F77","Research","Reduction in site-to-customer distance from regionalisation","to 2023",0.15,"%","S14",S,"","X"),
 _f("F78","Research","Reduction in middle-mile touchpoints from regionalisation","to 2023",0.12,"%","S14",S,"","X"),

 _f("F79","Returns","Return drop-off locations","Feb 2026",10000,"places","S19",note="'Over'"),
 _f("F80","Returns","US customers within 5 miles of a drop-off point","Feb 2026",0.8,"%","S19",note="'Four out of five'"),
 _f("F81","Network","Order processing time reduction at next-generation sites","Oct 2024",0.25,"%","S20",note="Company claim, 'up to'"),
 _f("F82","Network","Targeted peak cost-to-serve improvement at next-generation site","Oct 2024",0.25,"%","S20",note="A target, not a result"),
 _f("F83","Network","Unique products the Sparrow robotic arm can handle","Oct 2024",200e6,"products","S20",note="'Over'"),
 _f("F84","Delivery","Fastest pick-to-ready time in Same Day sites","2023",11,"minutes","S04",note="'As little as'; a best case, not an average"),
 _f("F85","Workforce","Drivers to be offered reinstatement under NLRB Region 13 complaint (Skokie)","Dec 2026",100,"drivers","S21",T,"'Over'. A complaint, not a ruling; no Amazon response in the source","X"),
 _f("F86","Workforce","People covered by approved joint-employer settlement (Palmdale)","Jun 2026",84,"people","S22",T,"Estimate. No admission of joint employment; union appealing","X"),
]

# Findings from studies that are not single numbers: finding, source, status, how far it applies
RESEARCH = [
 ("Orders delivered faster than average were more likely to be returned.","S15",T,"A global fashion retailer's US site; abstract only; not Amazon."),
 ("Promising faster delivery raised sales and profit, and also raised returns and lowered retention.","S16",T,"A US custom photo-product retailer; abstract only; not Amazon."),
]

# measure, availability, what we use, caution
KPIS = [
 ("Order fulfilment time","Not disclosed","Speed claims: same-day item counts, Amazon Now","No distribution of click-to-door times"),
 ("Inventory turnover","Proxy","Cost of sales / average inventory","Cost of sales is wider than cost of goods"),
 ("Delivery reliability","Not disclosed","ACSI delivery-quality score as context only","No on-time rate published"),
 ("Cost to serve","Direction only","Company statements; shipping and fulfilment ratios","Level per unit not published"),
 ("Returns rate","Not disclosed","NRF industry estimate","Return allowances are an accounting figure"),
 ("Capacity utilisation","Not disclosed","None","Floor space mixes fulfilment and data centres"),
 ("Customer satisfaction","External index","ACSI online retail","Survey index, US only"),
 ("Supply-chain resilience","Not disclosed","Own scenarios; 10-K risk factors","Judgement, not measurement"),
]

GAPS = [
 "Amazon publishes no click-to-door time distribution, on-time rate, returns rate, cost per unit level or capacity utilisation.",
 "Paid units are not parcels or shipments, so parcels per order cannot be derived.",
 "Year-on-year unit growth is published rounded, so implied cost per unit is directional.",
 "The Senate report, its press coverage and the INFORMS paper could not be read; they stay 'Search summary only'. The two delivery-speed studies were read as abstracts.",
 "The Senate report was issued by the committee's majority staff; Amazon disputes it.",
 "JD.com and Walmart define costs and inventory differently; comparisons are context, not a ranking.",
]


# ---- Milestone 2: process and bottleneck analysis (A: my reconstruction and judgement) ----
# no, step, lane, what happens, basis, source ids, what limits it, early symptom, data I would ask Amazon for
STEPS = [
 (1,"Inbound receiving","Fulfilment site","Stock from suppliers and sellers is unloaded into totes and sent to stow","Documented","S18","Dock and receiving labour; quality of inbound shipments","Trailers waiting; stock received but not yet buyable","Dock-to-stock hours; share of inbound with defects"),
 (2,"Network placement","Planning systems","Each item is positioned in a region and a tier of site","Assumed","S01 S05","Forecast accuracy; space in the right site","Long-distance and split shipments","Forecast error by SKU and region; share of orders filled from the home region"),
 (3,"Stow and storage","Fulfilment site","Items go into bins in robot-carried pods","Documented","S18 S20","Stow labour and station rate; cube space","Stow backlog; items hard to retrieve","Stow rate; bin fill; recordable injury rate at stow"),
 (4,"Order and delivery promise","Customer","Customer orders and is shown a delivery date; systems choose the node","Assumed","S16","Stock visibility and cut-off times","Missed promises; split orders","Parcels per order; promise hit rate"),
 (5,"Pick, pack and label","Fulfilment site","Robot brings pod, item is picked, boxed, weighed and labelled","Documented","S18","Pick and pack station rate at peak","Queues before pack; wrong box size","Units per labour hour; queue time; packaging per parcel"),
 (6,"Sort and dispatch","Fulfilment site","Parcels are sorted by destination and loaded","Documented","S18","Sorter capacity and departure times","Missed trailer departures","Share of parcels missing planned departure"),
 (7,"Line haul and last mile","Transport","Sortation centre, delivery station, then the customer by Amazon partners or carriers","Documented","S18 S01","Drivers, vehicles, stop density, fuel","Lower drops per route; rising cost per parcel","Stops per route hour; first-attempt delivery rate; cost per parcel"),
 (8,"Returns","Customer","Drop-off, consolidation, inspection, then resale, seller return, liquidation or donation","Documented","S19","Inspection capacity and time to decision","Stock waiting for inspection; value lost","Returns rate by category and delivery speed; days to disposition; value recovered"),
]

# route, typical range, promise, strength, where it can break, basis
ROUTES = [
 ("Large fulfilment centre","Very wide: millions of items","Next day or later, some same day","Selection and scale","Distance to customer; splits when stock sits elsewhere","Process documented for one site; speed mix assumed"),
 ("Same Day site","Top 90,000+ items","Same day or overnight","Company calls it the lowest cost to serve","Item not stocked locally; peak sortation capacity","Range and cost claim documented; failure points assumed"),
 ("Amazon Now micro-site","Thousands of items (reported)","About 30 minutes","Immediacy","Small baskets, low stop density, stock-outs","Coverage and range reported; economics assumed"),
]

# id, step no, failure mode, effect, severity, likelihood, hard-to-detect (all 1-5), why, sources
FAILURES = [
 ("B01",2,"Stock placed in the wrong region or tier","Longer distance, split shipments, missed speed promise",4,4,3,"10-K names inventory placement as a driver of net shipping cost","S01"),
 ("B02",4,"One order filled from several sites","Extra parcels and trips for the same revenue",4,4,2,"10-K: fewer units per shipment raises net shipping cost; visible in order data","S01"),
 ("B03",4,"Micro-site lacks an item in the basket","Second shipment, substitution or lost sale",3,4,3,"A narrow range is inherent in a small site; frequency is not public","S17"),
 ("B04",1,"Late or non-compliant inbound stock","Stock-outs, receiving rework",3,3,3,"Sellers are 61% of units; few long-term supplier arrangements","S01 S02"),
 ("B05",5,"Peak-season capacity or staffing shortfall","Upgrades, split shipments, long-zone shipments",4,4,2,"10-K says these costs rise regularly in the holiday season","S01"),
 ("B06",3,"Injury from repetitive high-pace work","Harm to staff, absence, turnover, quota regulation",5,3,3,"Senate majority staff allege above-industry injury rates; Amazon disputes this","S13"),
 ("B07",8,"Faster promises raise avoidable returns","Extra handling and transport; lower recovery",3,3,4,"Two studies in other settings; no Amazon data","S15 S16"),
 ("B08",8,"Returned stock waits too long for a decision","Markdown, liquidation instead of resale",3,3,3,"Process is documented; waiting time is not public","S19"),
 ("B09",7,"Delivery labour dispute or employment ruling","Route disruption, higher delivery cost",4,3,3,"Region 13 complaint, December 2026; an earlier case settled","S21 S22"),
 ("B10",7,"Low drop density on rural routes","High cost per parcel",3,4,2,"Over $4bn committed to rural expansion; density is lower by definition","S05"),
 ("B11",7,"Fuel and line-haul price shock","Cost rises faster than units",4,4,1,"Seen in 2026: surcharge and Q3 statement","S03 S12"),
 ("B12",7,"Severe weather closes sites or routes","Delays, rerouting",3,4,3,"10-K risk factor","S01"),
 ("B13",6,"Automation or system failure at a large site","Sudden loss of throughput",4,2,3,"Heavier automation concentrates dependency; no failure data public","S20"),
 ("B14",1,"Trade measures disrupt imported supply","Availability gaps, higher cost",3,3,3,"10-K risk factor on tariffs and trade restrictions","S01"),
]

SCALES = [
 ("Severity","1 = minor cost or delay","3 = material cost or service loss","5 = harm to people or network-wide failure"),
 ("Likelihood","1 = rare","3 = occasional","5 = continuous"),
 ("Hard to detect","1 = seen at once in routine data","3 = seen with a lag","5 = not seen until damage is done"),
]


# ---- Milestone 3: options and business case (A: judgement; S: simulated, not Amazon data) ----
CRITERIA = [("Cost to serve",0.25),("Customer experience",0.20),("Resilience",0.20),("Sustainability",0.10),("Safety and people",0.10),("Ease of delivery",0.15)]

# id, name, what it is, failure modes, scores in CRITERIA order (1-5), reason
OPTIONS = [
 ("O1","Demand-based placement across tiers","Forecast by item and area; rebalance stock between region, same-day and micro-site",("B01","B02"),(5,4,3,4,1,3),"Acts on the top-ranked failure mode; needs data and planning change"),
 ("O2","Order consolidation and delivery-day choice","Offer one-parcel or set-day delivery at checkout",("B02",),(4,2,2,4,2,5),"Cheap to launch; asks the customer to give up some speed"),
 ("O3","Tighter micro-site assortment","Stock the items that complete baskets, review weekly",("B03",),(3,4,2,2,1,4),"Fewer second shipments; limited to one tier"),
 ("O4","Returns prevention and faster disposition","Better product information; decide each return sooner",("B07","B08"),(3,3,2,4,1,3),"Evidence linking speed to returns comes from other retailers"),
 ("O5","Supplier and seller inbound reliability","Inbound scorecards, appointment discipline, dual sourcing",("B04","B14"),(2,3,4,2,2,3),"Protects availability; depends on seller behaviour"),
 ("O6","Gated robotics deployment","Expand automation only where pilot targets are met",("B13",),(4,3,2,2,4,1),"Large claimed gains, high capital and long lead time"),
 ("O7","Ergonomics and peak labour planning","Job rotation, rate design, earlier peak hiring",("B05","B06"),(2,2,4,1,5,3),"Main case is safety and peak reliability"),
 ("O8","Disruption playbooks","Pre-agreed triggers for weather, fuel, labour and trade shocks",("B09","B11","B12"),(1,3,5,1,3,4),"Cheap insurance; benefit seen only when something goes wrong"),
]

# key, label, unit, low, base, high.  All S: assumptions for one hypothetical metro same-day catchment.
BC_INPUTS = [
 ("orders_day","Orders per day in the catchment","orders",20000,30000,45000),
 ("parcels_order","Parcels per order today","parcels",1.15,1.30,1.45),
 ("cost_parcel","Delivery cost per parcel","USD",3.0,4.0,5.5),
 ("marginal","Share of delivery cost saved when a parcel is avoided","share",0.4,0.6,0.8),
 ("handle","Pick, pack and packaging cost per parcel","USD",0.6,0.9,1.3),
 ("disc","Discount rate","share",0.08,0.10,0.13),
 ("o1_split","O1: share of extra parcels removed","share",0.08,0.20,0.30),
 ("o1_dist","O1: saving in delivery cost from shorter distance","share",0.0,0.02,0.04),
 ("o1_stock","O1: extra stock held","USD",1.5e6,3.0e6,6.0e6),
 ("o1_hold","O1: annual holding cost of stock","share",0.15,0.20,0.28),
 ("o1_one","O1: one-off cost","USD",1.5e6,2.5e6,4.0e6),
 ("o1_run","O1: annual running cost","USD",0.5e6,0.8e6,1.2e6),
 ("o2_take","O2: share of orders choosing consolidation","share",0.08,0.15,0.25),
 ("o2_saved","O2: parcels saved per consolidated order","parcels",0.08,0.15,0.25),
 ("o2_inc","O2: incentive per consolidated order","USD",0.0,0.20,0.50),
 ("o2_one","O2: one-off cost","USD",0.3e6,0.6e6,1.0e6),
 ("o2_run","O2: annual running cost","USD",0.1e6,0.2e6,0.35e6),
 ("o7_staff","O7: site staff in the catchment","people",700,900,1200),
 ("o7_rate","O7: recordable injuries per 100 staff a year","cases",4,6,8),
 ("o7_case","O7: cost per recordable injury","USD",8000,15000,30000),
 ("o7_cut","O7: fall in injuries","share",0.05,0.15,0.30),
 ("o7_leave","O7: fall in annual staff turnover, points of staff","share",0.01,0.05,0.10),
 ("o7_hire","O7: cost to replace one person","USD",2000,3500,5000),
 ("o7_one","O7: one-off cost","USD",0.8e6,1.2e6,2.0e6),
 ("o7_run","O7: annual running cost","USD",0.3e6,0.5e6,0.8e6),
]
RAMP = (0.1, 0.7, 1.0, 1.0, 1.0)  # share of full benefit in years 1 to 5: pilot in year 1, scale-up to month 18
# inputs where a higher value lowers the result (used to build the downside and upside cases)
ADVERSE = {"disc","o1_stock","o1_hold","o1_one","o1_run","o2_inc","o2_one","o2_run","o7_one","o7_run"}

# id, what it needs, operational risks, how to contain them
DELIVERY = [
 ("O1","Item-by-area demand forecast; transfer capacity; planners who own tier rules","Forecast error moves stock the wrong way; extra stock ties up cash","Pilot one category; weekly in-stock and split-rate review; stop rule"),
 ("O2","Checkout change; promise logic; incentive budget","Customers dislike slower options; incentive paid to people who would have waited anyway","A/B test with a holdout group; cap the incentive; watch conversion"),
 ("O7","Ergonomics assessment; rotation rules; earlier peak recruitment","Throughput dips while rates change; benefits hard to attribute","Baseline injury and turnover first; phase by site; involve staff"),
]


# ---- Milestone 4: implementation (R: my recommendation) ----
# phase, start month, end month, work, gate to pass before the next phase
ROADMAP = [
 ("0. Baseline",0,3,"Measure parcels per order, home-area fill, forecast error, injury and turnover rates","Data can be trusted and enough orders are split to be worth fixing"),
 ("1. Pilot",3,9,"Placement pilot in one category and catchment with a holdout; consolidation A/B test; ergonomics at one site","At least 16% of extra parcels removed (break-even) with no fall in availability"),
 ("2. Scale",9,18,"Placement rules across the catchment; staffing and stock plan before peak; keep consolidation only if it pays","Run-rate benefit covers running cost after one peak season"),
 ("3. Extend",18,36,"Next catchments; reassess automation and returns with new evidence","Each new catchment passes the same pilot test"),
]
# workstream, start, end  (bars on the roadmap chart)
WORKSTREAMS = [
 ("Data baseline",0,3),("Demand-based placement",3,36),("Consolidation test",4,10),("Ergonomics and peak plan",3,18),
 ("Disruption playbooks",1,8),("Automation and returns review",18,24),
]
ROLES = ["Network planning","Fulfilment operations","Transport and last mile","Customer and checkout","Health and safety, HR","Finance"]
# activity, one of R (does), A (accountable), C (consulted), I (informed) per role
RACI = [
 ("Baseline and data","A","R","R","C","R","C"),
 ("Placement pilot and rollout","A","R","C","I","C","C"),
 ("Consolidation test","C","I","C","A","I","R"),
 ("Ergonomics and peak plan","C","R","C","I","A","C"),
 ("Disruption playbooks","R","A","R","C","C","I"),
 ("Gate decisions and benefit tracking","R","R","C","C","C","A"),
]
# perspective, KPI, definition, lead or lag, frequency, owner, target or trigger
KPI_FRAMEWORK = [
 ("Cost","Parcels per order","Parcels shipped / orders","Lead","Weekly","Network planning","Remove 20% of extra parcels; stop below 16%"),
 ("Cost","Cost per delivered unit","Fulfilment and delivery cost / units delivered","Lag","Monthly","Finance","Below holdout area"),
 ("Cost","Days of inventory","Average stock / daily cost of goods","Lag","Monthly","Network planning","Within the pilot's stock budget"),
 ("Customer","Promise hit rate","Orders delivered by promised time / orders","Lag","Daily","Transport and last mile","No worse than baseline"),
 ("Customer","Click-to-door time, median and 90th percentile","Hours from order to delivery","Lag","Weekly","Fulfilment operations","No worse than holdout"),
 ("Customer","Consolidation take-up and conversion","Share choosing it; checkout completion","Lead","Weekly","Customer and checkout","Take-up 15%; conversion unchanged"),
 ("Resilience","In-stock rate at local site","Items available locally / items demanded","Lead","Daily","Network planning","No fall during pilot"),
 ("Resilience","Forecast error","Weighted absolute error by item and area","Lead","Weekly","Network planning","Improve on baseline"),
 ("Resilience","Time to recover","Hours from disruption to normal promise","Lag","Per event","Fulfilment operations","Set after first two events"),
 ("People and planet","Recordable injury rate","Cases per 100 full-time staff","Lag","Monthly","Health and safety, HR","Falling; never traded for throughput"),
 ("People and planet","Staff turnover","Leavers / average headcount","Lag","Monthly","Health and safety, HR","5 points below baseline"),
 ("People and planet","Emissions per delivered parcel","Transport CO2e / parcels","Lag","Quarterly","Transport and last mile","Falling in total, not only per parcel"),
]
# risk, likelihood 1-5, impact 1-5, owner, mitigation, trigger
RISKS = [
 ("Forecast error moves stock the wrong way",3,4,"Network planning","Pilot one category; weekly review","In-stock rate falls two weeks running"),
 ("Extra stock ties up cash and space",3,3,"Finance","Stock budget fixed before the pilot","Days of inventory above budget"),
 ("Peak season swamps the pilot",4,3,"Fulfilment operations","Freeze changes before peak; compare with holdout","Pilot window overlaps November or December"),
 ("Customers reject slower options",3,3,"Customer and checkout","A/B test; keep the fast option visible","Checkout conversion falls"),
 ("Throughput pressure raises injuries",3,5,"Health and safety, HR","Injury rate is a gate condition","Injury rate rises in pilot site"),
 ("Staff or delivery partners resist change",3,3,"Health and safety, HR","Involve them in design; publish the measures","Turnover or grievances rise"),
 ("Delivery employment ruling changes cost",2,4,"Transport and last mile","Scenario the cost; monitor the case","Ruling against Amazon in the Region 13 case"),
 ("Benefits cannot be attributed",3,4,"Finance","Holdout areas agreed before launch","No difference measurable at gate"),
]
# scenario, what happens, early trigger, prepared response
SCENARIOS = [
 ("Peak demand above plan","Splits, upgrades and long-zone shipments rise","Forecast beaten by more than plan allows","Pre-position top items; earlier hiring; narrow the fastest promise by area"),
 ("Severe weather closes a site","Orders reroute; promises slip","Weather warning for a site or corridor","Shift demand to neighbouring sites; reset promises early and tell customers"),
 ("Fuel price shock","Line-haul and delivery cost rise","Fuel index moves past a set band","Raise delivery-day consolidation; fuller trailers; review surcharge"),
 ("Delivery labour disruption","Route capacity falls in an area","Notice of action or adverse ruling","Carrier backup; reduce same-day range in the area"),
]
# area, position today (evidence), recommendation
STRATEGY = [
 ("Network design","Eight US regions; over 85 Same Day sites; micro-sites in 300+ places [F][X]","Add sites where order density pays for them, not to a coverage target"),
 ("Supplier relationships","Few long-term arrangements with most suppliers; sellers are 61% of paid units [F]","Score inbound reliability; second sources for critical items"),
 ("Inventory positioning","Inventory $38.3bn at end 2025; placement named as a shipping cost driver [F]","Set explicit rules for which items sit at which tier; review weekly"),
 ("Logistics capacity","Own network plus a limited number of shipping companies [F]","Plan peak capacity by area; keep a tested backup carrier"),
 ("Last-mile delivery","Delivery partners, carriers and rural expansion of over $4bn [F]","Raise drops per route through delivery-day choice; track the labour case"),
 ("Automation and robotics","Over one million robots; next-generation sites claim up to 25% faster processing [F]","Expand at gates: measured cost, injury rate and uptime against claims"),
 ("Sustainability and emissions","Emissions per shipped unit down 7%; transport emissions up 11.5% [F][A]","Report absolute transport emissions beside intensity; count parcels avoided"),
 ("Disruption management","Weather, fuel, trade and labour listed or seen in 2026 [F][X]","Four playbooks with named triggers and owners"),
]
