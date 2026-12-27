# European Online Sports Goods Market Analysis

**Domain:** Data analytics, business intelligence, e-commerce  
**Tools:** Power BI, Eurostat  
**Context:** Individual university coursework, University of Oulu, 2026

## Problem

A hypothetical Finnish online sporting-goods retailer is evaluating expansion into European markets. The objective was to identify a market worth investigating, not to predict revenue or recommend an immediate launch.

## Approach

I compared nine European countries using Eurostat data for 2020–2024. The original analysis used 315 records (314 available values), compared recent changes in online purchasing and examined six age groups. I visualized the results in Power BI and prepared a decision-oriented presentation.

## Findings

| Indicator | Result |
| --- | ---: |
| Netherlands, 2024 purchase rate | 31.81% |
| Finland, 2024 purchase rate | 23.45% |
| Netherlands, change 2022–2024 | +2.54 percentage points |
| Germany, change 2022–2024 | +4.63 percentage points |
| Netherlands, ages 35–44, 2024 | 44.76% |

For eight of nine countries, ages 35–44 had the highest purchase rate. I recommended investigating the Netherlands first and keeping Germany as an alternative given its recent growth.

## Limitations and next steps

The indicator measures the proportion of individuals buying sports goods online (excluding sports clothing) in the previous three months; it does not measure customer spending, total market size or retailer revenue. Some estimates have limited reliability. The analysis ends in 2024. Competition, customer acquisition costs, delivery costs and a small-scale market test should inform the next investment decision.

## Data and reproduction

- [Eurostat dataset isoc_ec_ibgs](https://ec.europa.eu/eurostat/databrowser/view/isoc_ec_ibgs/default/table?lang=en): Internet purchases of goods or services; indicator I_BSPG, unit PC_IND.
- [summary_2024.csv](summary_2024.csv) contains the nine published country-level summary values from the original presentation, not the complete historical dataset.
- [review_summary.py](review_summary.py) is an AI-assisted **portfolio reproduction** of the ranking logic using Python's standard library. It is not the original Power BI implementation.
- [test_review_summary.py](test_review_summary.py) checks the expected market leaders, input validation, and ranking behavior.

### Run the reproduction

Use Python 3.10+; no additional packages are needed. From this folder:

```bash
python review_summary.py
python -m unittest -v
```

Expected results: Netherlands leads the 2024 purchase-rate ranking (31.81%), Germany has the largest 2022–2024 increase (+4.63 pp), and the Netherlands–Finland rate gap is 8.36 pp.

Source attribution: Eurostat. See [Eurostat copyright and reuse guidance](https://ec.europa.eu/eurostat/help/copyright-notice).
