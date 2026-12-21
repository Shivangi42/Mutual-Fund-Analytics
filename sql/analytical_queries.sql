SELECT
    scheme_name,
    fund_house,
    aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY strftime('%Y-%m', date)
ORDER BY month;

WITH yearly_sip AS (
    SELECT
        strftime('%Y', transaction_date) AS year,
        SUM(amount_inr) AS total_sip
    FROM fact_transactions
    WHERE UPPER(TRIM(transaction_type)) = 'SIP'
    GROUP BY strftime('%Y', transaction_date)
)
SELECT
    year,
    total_sip,
    LAG(total_sip) OVER (ORDER BY year) AS previous_year_sip,
    ROUND(
        (total_sip - LAG(total_sip) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(total_sip) OVER (ORDER BY year), 0),
        2
    ) AS yoy_growth_pct
FROM yearly_sip
ORDER BY year;

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct ASC;

SELECT
    scheme_name,
    fund_house,
    return_3yr_pct
FROM fact_performance
ORDER BY return_3yr_pct DESC
LIMIT 10;

SELECT
    category,
    ROUND(AVG(return_1yr_pct), 2) AS avg_1yr_return,
    ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return,
    ROUND(AVG(return_5yr_pct), 2) AS avg_5yr_return
FROM fact_performance
GROUP BY category
ORDER BY avg_3yr_return DESC;

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;

SELECT
    kyc_status,
    COUNT(*) AS investor_transactions
FROM fact_transactions
GROUP BY kyc_status
ORDER BY investor_transactions DESC;

SELECT
    scheme_name,
    fund_house,
    sharpe_ratio
FROM fact_performance
WHERE sharpe_ratio IS NOT NULL
ORDER BY sharpe_ratio DESC
LIMIT 10;