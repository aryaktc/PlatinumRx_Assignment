-- ============================================================
-- Hotel Management System - Query Solutions (Part A)
-- ============================================================


-- ============================================================
-- Q1. For every user in the system, get the user_id and
--     last booked room_no
-- ============================================================
-- Approach: Use a subquery / window function to find the booking
-- with the maximum booking_date per user, then return its room_no.

SELECT u.user_id,
       b.room_no AS last_booked_room_no
FROM   users u
JOIN   bookings b
  ON   u.user_id = b.user_id
WHERE  b.booking_date = (
           SELECT MAX(b2.booking_date)
           FROM   bookings b2
           WHERE  b2.user_id = u.user_id
       );

-- Alternative using ROW_NUMBER (works in MySQL 8+, PostgreSQL, SQL Server):
/*
SELECT user_id, room_no AS last_booked_room_no
FROM (
    SELECT u.user_id,
           b.room_no,
           ROW_NUMBER() OVER (
               PARTITION BY u.user_id
               ORDER BY b.booking_date DESC
           ) AS rn
    FROM   users u
    JOIN   bookings b ON u.user_id = b.user_id
) ranked
WHERE rn = 1;
*/


-- ============================================================
-- Q2. Get booking_id and total billing amount of every booking
--     created in November, 2021
-- ============================================================
-- Approach: Filter bookings to Nov 2021, join with booking_commercials
-- and items, compute SUM(item_quantity * item_rate) per booking.

SELECT b.booking_id,
       SUM(bc.item_quantity * i.item_rate) AS total_billing_amount
FROM   bookings b
JOIN   booking_commercials bc ON b.booking_id = bc.booking_id
JOIN   items i                ON bc.item_id   = i.item_id
WHERE  YEAR(b.booking_date)  = 2021
  AND  MONTH(b.booking_date) = 11
GROUP BY b.booking_id;


-- ============================================================
-- Q3. Get bill_id and bill amount of all the bills raised in
--     October, 2021 having bill amount > 1000
-- ============================================================
-- Approach: Group by bill_id, filter bill_date to Oct 2021,
-- compute total amount, and apply HAVING > 1000.

SELECT bc.bill_id,
       SUM(bc.item_quantity * i.item_rate) AS bill_amount
FROM   booking_commercials bc
JOIN   items i ON bc.item_id = i.item_id
WHERE  YEAR(bc.bill_date)  = 2021
  AND  MONTH(bc.bill_date) = 10
GROUP BY bc.bill_id
HAVING SUM(bc.item_quantity * i.item_rate) > 1000;


-- ============================================================
-- Q4. Determine the most ordered and least ordered item of each
--     month of year 2021
-- ============================================================
-- Approach: Aggregate total quantity ordered per item per month,
-- then use RANK() window function to find rank 1 (most) and
-- last rank (least) within each month.

WITH monthly_item_orders AS (
    SELECT MONTH(bc.bill_date)              AS order_month,
           i.item_id,
           i.item_name,
           SUM(bc.item_quantity)            AS total_quantity
    FROM   booking_commercials bc
    JOIN   items i ON bc.item_id = i.item_id
    WHERE  YEAR(bc.bill_date) = 2021
    GROUP BY MONTH(bc.bill_date), i.item_id, i.item_name
),
ranked AS (
    SELECT order_month,
           item_id,
           item_name,
           total_quantity,
           RANK() OVER (PARTITION BY order_month ORDER BY total_quantity DESC) AS rank_most,
           RANK() OVER (PARTITION BY order_month ORDER BY total_quantity ASC)  AS rank_least
    FROM   monthly_item_orders
)
SELECT order_month,
       item_name,
       total_quantity,
       CASE
           WHEN rank_most  = 1 THEN 'Most Ordered'
           WHEN rank_least = 1 THEN 'Least Ordered'
       END AS order_category
FROM   ranked
WHERE  rank_most = 1 OR rank_least = 1
ORDER BY order_month, order_category;


-- ============================================================
-- Q5. Find the customers with the second highest bill value
--     of each month of year 2021
-- ============================================================
-- Approach: Calculate bill value per customer per month,
-- rank them using DENSE_RANK(), and pick rank = 2.

WITH customer_monthly_bills AS (
    SELECT MONTH(bc.bill_date)              AS bill_month,
           b.user_id,
           u.name                           AS customer_name,
           SUM(bc.item_quantity * i.item_rate) AS total_bill_value
    FROM   booking_commercials bc
    JOIN   bookings b ON bc.booking_id = b.booking_id
    JOIN   users u    ON b.user_id     = u.user_id
    JOIN   items i    ON bc.item_id    = i.item_id
    WHERE  YEAR(bc.bill_date) = 2021
    GROUP BY MONTH(bc.bill_date), b.user_id, u.name
),
ranked AS (
    SELECT bill_month,
           user_id,
           customer_name,
           total_bill_value,
           DENSE_RANK() OVER (
               PARTITION BY bill_month
               ORDER BY total_bill_value DESC
           ) AS bill_rank
    FROM   customer_monthly_bills
)
SELECT bill_month,
       user_id,
       customer_name,
       total_bill_value
FROM   ranked
WHERE  bill_rank = 2
ORDER BY bill_month;
