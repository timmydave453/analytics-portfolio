-- 1. Overall distribution summary (all sample stations).
SELECT SUM(orders) AS total_orders,
       SUM(rice_bags) AS total_rice_bags,
       SUM(oil_units) AS total_oil_units,
       SUM(outstanding_ngn) AS outstanding_ngn
FROM station_distribution;

-- 2. Rank stations by outstanding balances; compare order shares.
WITH totals AS (
  SELECT SUM(orders) AS total_orders,
         SUM(outstanding_ngn) AS total_outstanding
  FROM station_distribution
)
SELECT station,
       orders,
       rice_bags,
       oil_units,
       outstanding_ngn,
       ROUND(100.0 * orders / NULLIF(total_orders, 0), 1) AS order_share_pct,
       ROUND(100.0 * outstanding_ngn / NULLIF(total_outstanding, 0), 1) AS outstanding_share_pct,
       DENSE_RANK() OVER (ORDER BY outstanding_ngn DESC) AS balance_rank
FROM station_distribution CROSS JOIN totals
ORDER BY balance_rank, station;

-- 3. Compare outstanding balances per order (not a payment or default rate).
SELECT station, ROUND(1.0 * outstanding_ngn / NULLIF(orders, 0), 2)
       AS outstanding_ngn_per_order
FROM station_distribution
ORDER BY outstanding_ngn_per_order DESC, station;
