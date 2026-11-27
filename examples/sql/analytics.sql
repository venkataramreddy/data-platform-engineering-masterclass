-- Portable analytical SQL (table creation/import differs by engine)
-- Expected source columns: transaction_id, customer_id, amount, status
SELECT customer_id, COUNT(*) AS successful_transactions, SUM(amount) AS total_spend
FROM transactions
WHERE status = 'SUCCESS'
GROUP BY customer_id
ORDER BY total_spend DESC;

-- Deterministic latest record selection requires updated_at and a stable tie breaker.
WITH ranked AS (
 SELECT *, ROW_NUMBER() OVER (PARTITION BY transaction_id ORDER BY updated_at DESC, ingest_sequence DESC) AS rn
 FROM transaction_updates
)
SELECT * FROM ranked WHERE rn = 1;
