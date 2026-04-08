-- ============================================================
-- Clinic Management System - Query Solutions (Part B)
-- ============================================================


-- ============================================================
-- Q1. Find the revenue we got from each sales channel
--     in a given year
-- ============================================================
-- Change @year value as needed. Using 2021 for demonstration.

SET @year = 2021;

SELECT sales_channel,
       SUM(amount) AS total_revenue
FROM   clinic_sales
WHERE  YEAR(datetime) = @year
GROUP BY sales_channel
ORDER BY total_revenue DESC;


-- ============================================================
-- Q2. Find top 10 the most valuable customers for a given year
-- ============================================================
-- "Most valuable" = highest total spending.

SET @year = 2021;

SELECT c.uid,
       c.name,
       SUM(cs.amount) AS total_spent
FROM   clinic_sales cs
JOIN   customer c ON cs.uid = c.uid
WHERE  YEAR(cs.datetime) = @year
GROUP BY c.uid, c.name
ORDER BY total_spent DESC
LIMIT 10;


-- ============================================================
-- Q3. Find month-wise revenue, expense, profit and status
--     (profitable / not-profitable) for a given year
-- ============================================================
-- Approach: Aggregate revenue and expenses separately by month,
-- then join them to compute profit and status.

SET @year = 2021;

WITH monthly_revenue AS (
    SELECT MONTH(datetime) AS month_num,
           SUM(amount)     AS revenue
    FROM   clinic_sales
    WHERE  YEAR(datetime) = @year
    GROUP BY MONTH(datetime)
),
monthly_expenses AS (
    SELECT MONTH(datetime) AS month_num,
           SUM(amount)     AS expense
    FROM   expenses
    WHERE  YEAR(datetime) = @year
    GROUP BY MONTH(datetime)
)
SELECT r.month_num                         AS month,
       r.revenue,
       COALESCE(e.expense, 0)              AS expense,
       (r.revenue - COALESCE(e.expense, 0)) AS profit,
       CASE
           WHEN (r.revenue - COALESCE(e.expense, 0)) > 0
               THEN 'Profitable'
           ELSE 'Not Profitable'
       END                                 AS status
FROM   monthly_revenue r
LEFT JOIN monthly_expenses e ON r.month_num = e.month_num
ORDER BY r.month_num;


-- ============================================================
-- Q4. For each city find the most profitable clinic
--     for a given month
-- ============================================================
-- Approach: Calculate profit per clinic for the given month,
-- then rank clinics within each city by profit and pick rank 1.

SET @year  = 2021;
SET @month = 9;   -- Change month (1-12) as needed

WITH clinic_revenue AS (
    SELECT cid,
           SUM(amount) AS revenue
    FROM   clinic_sales
    WHERE  YEAR(datetime) = @year AND MONTH(datetime) = @month
    GROUP BY cid
),
clinic_expense AS (
    SELECT cid,
           SUM(amount) AS expense
    FROM   expenses
    WHERE  YEAR(datetime) = @year AND MONTH(datetime) = @month
    GROUP BY cid
),
clinic_profit AS (
    SELECT cl.cid,
           cl.clinic_name,
           cl.city,
           cl.state,
           COALESCE(cr.revenue, 0)                                  AS revenue,
           COALESCE(ce.expense, 0)                                  AS expense,
           (COALESCE(cr.revenue, 0) - COALESCE(ce.expense, 0))      AS profit
    FROM   clinics cl
    LEFT JOIN clinic_revenue cr ON cl.cid = cr.cid
    LEFT JOIN clinic_expense ce ON cl.cid = ce.cid
),
ranked AS (
    SELECT *,
           RANK() OVER (PARTITION BY city ORDER BY profit DESC) AS rnk
    FROM   clinic_profit
)
SELECT city,
       cid,
       clinic_name,
       revenue,
       expense,
       profit
FROM   ranked
WHERE  rnk = 1
ORDER BY city;


-- ============================================================
-- Q5. For each state find the second least profitable clinic
--     for a given month
-- ============================================================
-- Approach: Same as Q4 but partition by state, rank ASC (least
-- profitable first), and pick rank = 2.

SET @year  = 2021;
SET @month = 9;   -- Change month (1-12) as needed

WITH clinic_revenue AS (
    SELECT cid,
           SUM(amount) AS revenue
    FROM   clinic_sales
    WHERE  YEAR(datetime) = @year AND MONTH(datetime) = @month
    GROUP BY cid
),
clinic_expense AS (
    SELECT cid,
           SUM(amount) AS expense
    FROM   expenses
    WHERE  YEAR(datetime) = @year AND MONTH(datetime) = @month
    GROUP BY cid
),
clinic_profit AS (
    SELECT cl.cid,
           cl.clinic_name,
           cl.city,
           cl.state,
           COALESCE(cr.revenue, 0)                                  AS revenue,
           COALESCE(ce.expense, 0)                                  AS expense,
           (COALESCE(cr.revenue, 0) - COALESCE(ce.expense, 0))      AS profit
    FROM   clinics cl
    LEFT JOIN clinic_revenue cr ON cl.cid = cr.cid
    LEFT JOIN clinic_expense ce ON cl.cid = ce.cid
),
ranked AS (
    SELECT *,
           DENSE_RANK() OVER (PARTITION BY state ORDER BY profit ASC) AS rnk
    FROM   clinic_profit
)
SELECT state,
       cid,
       clinic_name,
       city,
       revenue,
       expense,
       profit
FROM   ranked
WHERE  rnk = 2
ORDER BY state;
