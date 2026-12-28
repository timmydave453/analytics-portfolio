# David Sobowale | Data & Business Operations Analyst

I turn operational data into actionable insights, dashboards and automated workflows. My background spans economics, revenue administration, tax audit support, financial reconciliation and reporting.

[Live portfolio](https://davidsobowale.vercel.app/) · [Download CV](https://davidsobowale.vercel.app/Sobowale-David-Timilehin-CV.pdf) · [LinkedIn](https://www.linkedin.com/in/david-sobowale-b94a9530b/)

## Selected analytics projects

| Project | Tools | Decision or outcome |
|---|---|---|
| [Revenue & compliance analysis](https://davidsobowale.vercel.app/case-studies/revenue.html) | Excel, reporting | Identify taxpayer follow-up priorities; professional team revenue contribution of over ₦90M across two LIRS postings |
| [Amazon delivery reliability](https://davidsobowale.vercel.app/case-studies/amazon.html) | Excel | Select where to test extra shift allocation using 4,243 simulated parcel records |
| [Mowe–Ofada rainfall](mowe/) | Python, Excel | Plan preventive drain clearing before May using 167 complete months of hourly rainfall |
| [Payment reconciliation](https://davidsobowale.vercel.app/case-studies/reconciliation.html) | Excel | Match fictional receipts and invoices, identify duplicate references and rank balances |
| [TACMSL distribution](https://davidsobowale.vercel.app/case-studies/distribution.html) | Google Sheets, web reporting | Allocate stock and prioritise outstanding balance follow-up |
| [SQL practice companion](sql-distribution/) | SQLite, Python | Reproduce station summary, rank outstanding balances and calculate shares on synthetic data |

## Interactive demonstration: cooperative distribution

[Open the live station dashboard](https://davidsobowale.vercel.app/#distribution-demo) and select a station. The dashboard updates orders, rice, oil and outstanding balance together.

| Sample station | Orders | Rice bags | Oil units | Outstanding |
| --- | ---: | ---: | ---: | ---: |
| A | 24 | 30 | 18 | ₦180,000 |
| B | 19 | 25 | 12 | ₦140,000 |
| C | 17 | 20 | 10 | ₦90,000 |
| **Total** | **60** | **75** | **40** | **₦410,000** |

[Sample CSV](data/station-distribution-sample.csv) · [SQL queries and reproduction instructions](sql-distribution/)

## Project evidence and findings

### Amazon delivery reliability
West recorded 181 high-load delays versus North's 103, although North had the higher late rate. The forecast estimated 26 late deliveries in week 25. The dataset is simulated; the proposed shift change was not an implemented Amazon intervention. [Original project post](https://www.linkedin.com/feed/update/urn:li:activity:7537057880265519104/).

### Mowe–Ofada rainfall
May averaged 11 heavy storms; June averaged 269 mm of rainfall. The recommendation is to complete preventive drainage clearing by the end of April. [Excel dashboard](mowe/Mowe_analysis.xlsx) · [Works memo](mowe/Mowe_works_memo.pdf) · [Data and code archive](mowe/Mowe_portfolio.zip).

### Revenue performance reporting
Collections can increase from ₦12M to ₦14M while target attainment falls from 80% to 70% if target rises from ₦15M to ₦20M. Showing actuals, attainment and gap makes the change visible. [Synthetic browser dashboard](https://davidsobowale.vercel.app/#revenue-collection-excel).

### Excel executive reporting
The [BAG workbook summary](https://davidsobowale.vercel.app/#analytics) reports 21,411 worksheet rows across 10 worksheets, including a compilation tab. These figures are worksheet-row totals, not deduplicated customer or file counts.

## Other systems

[Selah / Gloryland Presenter](https://github.com/timmydave453/Gloryland--Presenter-2) · [Gloryland Connect](https://gloryland-connect.vercel.app/) · [RFM Connect](https://rfm-connect.vercel.app/) · [Pulpit Cue overview](https://davidsobowale.vercel.app/#pulpit-cue)

## Repository guide

- `data/` — public synthetic station distribution CSV
- `mowe/` — rainfall workbook, works memo and project archive
- `sql-distribution/` — reproducible SQL practice companion

## Data and disclosure

Public examples distinguish simulated data from professional experience. Real taxpayer, cooperative membership, payment and customer records are not included here. The public-facing revenue example uses newly created synthetic figures; it is not the original operational workbook. The SQL companion is an educational demonstration added to support practice and discussion, not a claim of prior production database work.
