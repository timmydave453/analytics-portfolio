# SQL station distribution — practice demonstration

**Tools:** SQLite, Python standard library · **Dataset:** [Three synthetic station-level rows](../data/station-distribution-sample.csv)

## Business question

How should an operations team allocate rice and oil, and which station's outstanding balance should be reviewed first?

This is a small SQL practice companion to the existing [TACMSL case study](https://davidsobowale.vercel.app/case-studies/distribution.html). It was added as a portfolio learning exercise, not as evidence of production SQL deployment or access to real member records.

## Run locally

Requires Python 3 with SQLite 3.25 or newer (window functions); no third-party packages.

```sh
python sql-distribution/run.py
```

The script loads the repository's CSV into an in-memory SQLite table and executes [queries.sql](queries.sql).

## Checked outputs

- Overall: **60 orders, 75 rice bags, 40 oil units, ₦410,000 outstanding**.
- Station A ranks first by outstanding balance: ₦180,000 (43.9% of the total), and 40% of orders.
- Station A also has the highest outstanding balance per order: ₦7,500.

Use total balances to prioritise follow-up while allocating stock according to commodity quantities. Outstanding balance per order is not a default rate: the sample includes no payment dates, customer records or total order values.

## SQL skills demonstrated

- Table schema, constraints and CSV ingestion
- Aggregation with SUM
- Common table expression, CROSS JOIN and percentage calculations
- DENSE_RANK window function
- NULLIF protection against division by zero

[Try the interactive dashboard](https://davidsobowale.vercel.app/#distribution-demo).
