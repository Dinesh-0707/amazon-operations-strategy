# Source checks

25 December 2026. Figures and sources are in `Amazon_Operations_Evidence.xlsx`.

## How each source was read

| Status | Meaning | Sources |
|---|---|---|
| Read - primary | The filing or company page itself | S01, S02, S04–S09 |
| Read - third party | A transcript, index or research page | S03, S10, S11 |
| Search summary only | The page was blocked or not opened | S12–S17 |

Do not quote a "Search summary only" figure in the report without saying so, or open the source first.
S14 (INFORMS), S15 and S16 (academic) and S13 (Senate findings) are worth opening by hand before the report.

## What the evidence changed

1. **Same-day sites are not the cost problem.** Amazon's 2023 letter says its Same Day facilities are its lowest cost to serve in the network. The plan's "more, smaller nodes raise cost" was too broad. The open question is narrower: what happens when stock and orders spread further, into Amazon Now micro-sites and rural delivery, and when grocery adds low-value units.
2. **Emissions per shipped unit fell 7% in 2025**, while transport and distribution emissions rose 11.5% in total (my calculation). Efficiency is improving but volume outruns it. Total footprint growth of 16% includes AWS and must not be blamed on retail.
3. **Shipping cost growth overtook unit growth in one quarter only** (Q2 2026), which also had fuel inflation and the June Prime Day. It is a warning sign, not a trend.
4. **Customer satisfaction slipped slightly**: ACSI online retail 83 to 82 for Amazon, 75 to 77 for Walmart. A one-point move is small.

## Checks run

`python 01_evidence/check_workbook.py`: 31 of 31 pass. It recalculates the workbook formulas with the `formulas` library, compares them with Python, and checks five growth rates against what the sources themselves report. The workbook has not been opened and recalculated in Excel.

## Added for the process and risk analysis

| Source | Status | Note |
|---|---|---|
| S18 Amazon fulfilment centre tour (2023) | Read through an automated page reader | One Texas site, not a network specification |
| S19 Amazon returns page (updated February 2026) | Read through an automated page reader | |
| S20 Amazon next-generation centres (2024) | Read through an automated page reader | "Up to 25%" is a company claim; the cost-to-serve 25% is a target |
| S21 Teamsters release (21 December 2026) | Read; union source | Headline says "Amazon is employer". It is a regional **complaint**, not a ruling. No Amazon response given |
| S22 FreightWaves on the settlement (June 2026) | Read; trade press | No admission of joint employment; union appealing |

A wire copy of S21 refused automated reading and was not used.

## Re-checked before the report

| Source | Now | Note |
|---|---|---|
| S12 Supply Chain Dive surcharge | Read | 3.5% from 17 April 2026, US and Canada |
| S15 Masuch et al. | Abstract read | A global fashion retailer's US site |
| S16 Cui et al. | Abstract read | A US custom photo-product retailer |
| S17 Retail Dive, Amazon Now | Read | Over 300 cities and towns in 18 states; 'thousands of items' |
| S13 NPR on the Senate report | Still unread | Timed out |
| S14 INFORMS paper | Still unread | Refused automated reading; its figures are not used in the report |

