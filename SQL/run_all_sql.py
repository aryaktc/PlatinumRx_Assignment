"""
Run all Hotel & Clinic SQL scripts using SQLite and display results.
SQLite is built into Python — no external DB needed.
Note: Some MySQL functions are replaced with SQLite equivalents.
"""

import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

DIVIDER = "=" * 70
SUBDIV  = "-" * 70

def run(sql, title=None):
    """Execute SQL and print results if it's a SELECT."""
    if title:
        print(f"\n{DIVIDER}")
        print(f"  {title}")
        print(DIVIDER)
    try:
        cur.execute(sql)
        if sql.strip().upper().startswith("SELECT") or sql.strip().upper().startswith("WITH"):
            cols = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            # Calculate column widths
            widths = [len(c) for c in cols]
            for row in rows:
                for i, val in enumerate(row):
                    widths[i] = max(widths[i], len(str(val)))
            # Print header
            header = " | ".join(f"{c:<{widths[i]}}" for i, c in enumerate(cols))
            print(f"  {header}")
            print(f"  {'-+-'.join('-' * w for w in widths)}")
            # Print rows
            for row in rows:
                line = " | ".join(f"{str(v):<{widths[i]}}" for i, v in enumerate(row))
                print(f"  {line}")
            print(f"\n  ({len(rows)} row(s) returned)")
        else:
            conn.commit()
    except Exception as e:
        print(f"  ERROR: {e}")


# ══════════════════════════════════════════════════════════════════
# PART 1: HOTEL MANAGEMENT SYSTEM — SCHEMA SETUP
# ══════════════════════════════════════════════════════════════════
print("\n" + "█" * 70)
print("  HOTEL MANAGEMENT SYSTEM")
print("█" * 70)

# --- Create Tables ---
run("DROP TABLE IF EXISTS booking_commercials")
run("DROP TABLE IF EXISTS bookings")
run("DROP TABLE IF EXISTS items")
run("DROP TABLE IF EXISTS users")

run("""
CREATE TABLE users (
    user_id         VARCHAR(50) PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    phone_number    VARCHAR(15),
    mail_id         VARCHAR(100),
    billing_address VARCHAR(255)
)""")

run("""
CREATE TABLE items (
    item_id     VARCHAR(50) PRIMARY KEY,
    item_name   VARCHAR(100) NOT NULL,
    item_rate   DECIMAL(10, 2) NOT NULL
)""")

run("""
CREATE TABLE bookings (
    booking_id   VARCHAR(50) PRIMARY KEY,
    booking_date DATETIME NOT NULL,
    room_no      VARCHAR(50) NOT NULL,
    user_id      VARCHAR(50) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
)""")

run("""
CREATE TABLE booking_commercials (
    id              VARCHAR(50) PRIMARY KEY,
    booking_id      VARCHAR(50) NOT NULL,
    bill_id         VARCHAR(50) NOT NULL,
    bill_date       DATETIME NOT NULL,
    item_id         VARCHAR(50) NOT NULL,
    item_quantity   DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id),
    FOREIGN KEY (item_id) REFERENCES items(item_id)
)""")

# --- Insert Data ---
cur.executemany("INSERT INTO users VALUES (?,?,?,?,?)", [
    ('21wrcxuy-67erfn', 'John Doe',    '9700000001', 'john.doe@example.com',    'XX, Street Y, ABC City'),
    ('34hjkl98-ab12cd', 'Jane Smith',  '9700000002', 'jane.smith@example.com',  '12, Main Rd, XYZ Town'),
    ('56mnop34-ef56gh', 'Alice Brown', '9700000003', 'alice.brown@example.com', '45, Park Ave, DEF City'),
    ('78qrst56-ij78kl', 'Bob Wilson',  '9700000004', 'bob.wilson@example.com',  '78, Lake St, GHI Town'),
    ('90uvwx78-mn90op', 'Carol Davis', '9700000005', 'carol.davis@example.com', '90, Hill Rd, JKL City'),
])

cur.executemany("INSERT INTO items VALUES (?,?,?)", [
    ('itm-a9e8-q8fu',  'Tawa Paratha',    18.00),
    ('itm-a07vh-aer8', 'Mix Veg',         89.00),
    ('itm-w978-23u4',  'Butter Naan',     25.00),
    ('itm-b3k9-r7f2',  'Paneer Tikka',   150.00),
    ('itm-c5m1-t9h4',  'Dal Makhani',    120.00),
    ('itm-d7o3-v1j6',  'Chicken Biryani', 200.00),
    ('itm-e9q5-x3l8',  'Masala Chai',     30.00),
    ('itm-f1s7-z5n0',  'Cold Coffee',     80.00),
])

cur.executemany("INSERT INTO bookings VALUES (?,?,?,?)", [
    ('bk-09f3e-95hj', '2021-09-23 07:36:48', 'rm-bhf9-aerjn', '21wrcxuy-67erfn'),
    ('bk-a1b2c-d3e4', '2021-11-05 14:20:00', 'rm-c4d5-f6g7',  '21wrcxuy-67erfn'),
    ('bk-f5g6h-i7j8', '2021-11-18 09:15:30', 'rm-h8i9-j0k1',  '21wrcxuy-67erfn'),
    ('bk-k1l2m-n3o4', '2021-10-12 11:00:00', 'rm-l2m3-n4o5',  '34hjkl98-ab12cd'),
    ('bk-p5q6r-s7t8', '2021-11-22 16:45:00', 'rm-p6q7-r8s9',  '34hjkl98-ab12cd'),
    ('bk-u9v0w-x1y2', '2021-08-01 08:30:00', 'rm-t0u1-v2w3',  '56mnop34-ef56gh'),
    ('bk-z3a4b-c5d6', '2021-10-25 13:10:00', 'rm-x4y5-z6a7',  '56mnop34-ef56gh'),
    ('bk-e7f8g-h9i0', '2021-11-03 10:00:00', 'rm-b8c9-d0e1',  '78qrst56-ij78kl'),
    ('bk-q034-q4o',   '2021-09-23 08:00:00', 'rm-f2g3-h4i5',  '90uvwx78-mn90op'),
    ('bk-j1k2l-m3n4', '2021-12-15 17:30:00', 'rm-j6k7-l8m9',  '90uvwx78-mn90op'),
])

cur.executemany("INSERT INTO booking_commercials VALUES (?,?,?,?,?,?)", [
    ('q34r-3q4o8-q34u',  'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a9e8-q8fu',  3),
    ('q3o4-ahf32-o2u4',  'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a07vh-aer8', 1),
    ('134lr-oyfo8-3qk4', 'bk-09f3e-95hj', 'bl-34qhd-r7h8', '2021-09-23 12:05:37', 'itm-w978-23u4',  0.5),
    ('bc01-nov-001', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-b3k9-r7f2',  2),
    ('bc01-nov-002', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-c5m1-t9h4',  1),
    ('bc01-nov-003', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-e9q5-x3l8',  3),
    ('bc02-nov-001', 'bk-f5g6h-i7j8', 'bl-nov-jd-02', '2021-11-18 20:00:00', 'itm-d7o3-v1j6',  4),
    ('bc02-nov-002', 'bk-f5g6h-i7j8', 'bl-nov-jd-02', '2021-11-18 20:00:00', 'itm-f1s7-z5n0',  2),
    ('bc03-oct-001', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-b3k9-r7f2',  5),
    ('bc03-oct-002', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-c5m1-t9h4',  3),
    ('bc03-oct-003', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-a9e8-q8fu',  2),
    ('bc04-nov-001', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-d7o3-v1j6',  3),
    ('bc04-nov-002', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-b3k9-r7f2',  1),
    ('bc04-nov-003', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-e9q5-x3l8',  2),
    ('bc05-aug-001', 'bk-u9v0w-x1y2', 'bl-aug-ab-01', '2021-08-01 10:00:00', 'itm-a9e8-q8fu',  10),
    ('bc05-aug-002', 'bk-u9v0w-x1y2', 'bl-aug-ab-01', '2021-08-01 10:00:00', 'itm-f1s7-z5n0',  5),
    ('bc06-oct-001', 'bk-z3a4b-c5d6', 'bl-oct-ab-01', '2021-10-25 14:30:00', 'itm-e9q5-x3l8',  4),
    ('bc06-oct-002', 'bk-z3a4b-c5d6', 'bl-oct-ab-01', '2021-10-25 14:30:00', 'itm-w978-23u4',  2),
    ('bc07-nov-001', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-d7o3-v1j6',  6),
    ('bc07-nov-002', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-c5m1-t9h4',  2),
    ('bc07-nov-003', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-a07vh-aer8', 3),
    ('34qj-k3q4h-q34k', 'bk-q034-q4o', 'bl-sep-cd-01', '2021-09-23 09:00:00', 'itm-b3k9-r7f2', 1),
    ('34qj-k3q4h-q34m', 'bk-q034-q4o', 'bl-sep-cd-01', '2021-09-23 09:00:00', 'itm-c5m1-t9h4', 2),
    ('bc08-dec-001', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-d7o3-v1j6',  2),
    ('bc08-dec-002', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-b3k9-r7f2',  3),
    ('bc08-dec-003', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-e9q5-x3l8',  1),
])
conn.commit()

print("\n  ✅ Hotel schema created and data inserted successfully!")
print(f"     - users: 5 rows | items: 8 rows | bookings: 10 rows | booking_commercials: 25 rows")


# ══════════════════════════════════════════════════════════════════
# PART A — HOTEL QUERIES
# ══════════════════════════════════════════════════════════════════

# --- Q1: Last booked room per user ---
run("""
SELECT u.user_id,
       u.name,
       b.room_no AS last_booked_room_no
FROM   users u
JOIN   bookings b ON u.user_id = b.user_id
WHERE  b.booking_date = (
           SELECT MAX(b2.booking_date)
           FROM   bookings b2
           WHERE  b2.user_id = u.user_id
       )
""", "Q1: Last Booked Room per User")

# --- Q2: Booking total billing for Nov 2021 ---
run("""
SELECT b.booking_id,
       ROUND(SUM(bc.item_quantity * i.item_rate), 2) AS total_billing_amount
FROM   bookings b
JOIN   booking_commercials bc ON b.booking_id = bc.booking_id
JOIN   items i                ON bc.item_id   = i.item_id
WHERE  strftime('%Y', b.booking_date) = '2021'
  AND  strftime('%m', b.booking_date) = '11'
GROUP BY b.booking_id
""", "Q2: Total Billing for Bookings in November 2021")

# --- Q3: Bills in Oct 2021 with amount > 1000 ---
run("""
SELECT bc.bill_id,
       ROUND(SUM(bc.item_quantity * i.item_rate), 2) AS bill_amount
FROM   booking_commercials bc
JOIN   items i ON bc.item_id = i.item_id
WHERE  strftime('%Y', bc.bill_date) = '2021'
  AND  strftime('%m', bc.bill_date) = '10'
GROUP BY bc.bill_id
HAVING SUM(bc.item_quantity * i.item_rate) > 1000
""", "Q3: Bills in October 2021 with Amount > 1000")

# --- Q4: Most and least ordered item per month in 2021 ---
run("""
WITH monthly_item_orders AS (
    SELECT CAST(strftime('%m', bc.bill_date) AS INTEGER) AS order_month,
           i.item_id,
           i.item_name,
           SUM(bc.item_quantity) AS total_quantity
    FROM   booking_commercials bc
    JOIN   items i ON bc.item_id = i.item_id
    WHERE  strftime('%Y', bc.bill_date) = '2021'
    GROUP BY strftime('%m', bc.bill_date), i.item_id, i.item_name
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
ORDER BY order_month, order_category DESC
""", "Q4: Most & Least Ordered Item per Month (2021)")

# --- Q5: Customer with 2nd highest bill per month in 2021 ---
run("""
WITH customer_monthly_bills AS (
    SELECT CAST(strftime('%m', bc.bill_date) AS INTEGER) AS bill_month,
           b.user_id,
           u.name AS customer_name,
           ROUND(SUM(bc.item_quantity * i.item_rate), 2) AS total_bill_value
    FROM   booking_commercials bc
    JOIN   bookings b ON bc.booking_id = b.booking_id
    JOIN   users u    ON b.user_id     = u.user_id
    JOIN   items i    ON bc.item_id    = i.item_id
    WHERE  strftime('%Y', bc.bill_date) = '2021'
    GROUP BY strftime('%m', bc.bill_date), b.user_id, u.name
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
ORDER BY bill_month
""", "Q5: Customer with 2nd Highest Bill per Month (2021)")


# ══════════════════════════════════════════════════════════════════
# PART 2: CLINIC MANAGEMENT SYSTEM — SCHEMA SETUP
# ══════════════════════════════════════════════════════════════════
print("\n\n" + "█" * 70)
print("  CLINIC MANAGEMENT SYSTEM")
print("█" * 70)

run("DROP TABLE IF EXISTS expenses")
run("DROP TABLE IF EXISTS clinic_sales")
run("DROP TABLE IF EXISTS customer")
run("DROP TABLE IF EXISTS clinics")

run("""
CREATE TABLE clinics (
    cid         VARCHAR(50) PRIMARY KEY,
    clinic_name VARCHAR(100) NOT NULL,
    city        VARCHAR(100),
    state       VARCHAR(100),
    country     VARCHAR(100)
)""")

run("""
CREATE TABLE customer (
    uid    VARCHAR(50) PRIMARY KEY,
    name   VARCHAR(100) NOT NULL,
    mobile VARCHAR(15)
)""")

run("""
CREATE TABLE clinic_sales (
    oid            VARCHAR(50) PRIMARY KEY,
    uid            VARCHAR(50) NOT NULL,
    cid            VARCHAR(50) NOT NULL,
    amount         DECIMAL(12, 2) NOT NULL,
    datetime       DATETIME NOT NULL,
    sales_channel  VARCHAR(50) NOT NULL,
    FOREIGN KEY (uid) REFERENCES customer(uid),
    FOREIGN KEY (cid) REFERENCES clinics(cid)
)""")

run("""
CREATE TABLE expenses (
    eid         VARCHAR(50) PRIMARY KEY,
    cid         VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    amount      DECIMAL(12, 2) NOT NULL,
    datetime    DATETIME NOT NULL,
    FOREIGN KEY (cid) REFERENCES clinics(cid)
)""")

# Insert clinic data
cur.executemany("INSERT INTO clinics VALUES (?,?,?,?,?)", [
    ('cnc-0100001', 'HealthFirst Clinic',  'Mumbai',    'Maharashtra',  'India'),
    ('cnc-0100002', 'CareWell Clinic',     'Pune',      'Maharashtra',  'India'),
    ('cnc-0100003', 'MediCure Clinic',     'Bangalore', 'Karnataka',    'India'),
    ('cnc-0100004', 'WellLife Clinic',     'Mysore',    'Karnataka',    'India'),
    ('cnc-0100005', 'PrimeCare Clinic',    'Chennai',   'Tamil Nadu',   'India'),
    ('cnc-0100006', 'VitalCare Clinic',    'Coimbatore','Tamil Nadu',   'India'),
    ('cnc-0100007', 'TrustMed Clinic',     'Delhi',     'Delhi',        'India'),
    ('cnc-0100008', 'GreenLife Clinic',    'Noida',     'Uttar Pradesh','India'),
])

cur.executemany("INSERT INTO customer VALUES (?,?,?)", [
    ('bk-09f3e-95hj', 'Jon Doe',       '9700000001'),
    ('bk-12a3b-45cd', 'Sara Connor',   '9700000002'),
    ('bk-67e8f-90gh', 'Mike Ross',     '9700000003'),
    ('bk-34i5j-67kl', 'Rachel Green',  '9700000004'),
    ('bk-89m0n-12op', 'David Warner',  '9700000005'),
    ('bk-56q7r-89st', 'Emily Clark',   '9700000006'),
    ('bk-23u4v-56wx', 'Chris Evans',   '9700000007'),
    ('bk-78y9z-01ab', 'Natasha Roy',   '9700000008'),
])

cur.executemany("INSERT INTO clinic_sales VALUES (?,?,?,?,?,?)", [
    ('ord-00100-00100', 'bk-09f3e-95hj', 'cnc-0100001', 24999, '2021-01-10 10:30:00', 'online'),
    ('ord-00100-00101', 'bk-12a3b-45cd', 'cnc-0100002', 15000, '2021-01-15 14:00:00', 'walk-in'),
    ('ord-00100-00102', 'bk-67e8f-90gh', 'cnc-0100003', 32000, '2021-01-20 09:15:00', 'referral'),
    ('ord-00200-00100', 'bk-34i5j-67kl', 'cnc-0100004', 18500, '2021-02-05 11:00:00', 'online'),
    ('ord-00200-00101', 'bk-89m0n-12op', 'cnc-0100005', 27500, '2021-02-14 16:30:00', 'walk-in'),
    ('ord-00200-00102', 'bk-56q7r-89st', 'cnc-0100001', 12000, '2021-02-22 08:45:00', 'online'),
    ('ord-00300-00100', 'bk-23u4v-56wx', 'cnc-0100006', 45000, '2021-03-03 12:00:00', 'referral'),
    ('ord-00300-00101', 'bk-78y9z-01ab', 'cnc-0100007', 20000, '2021-03-18 15:20:00', 'walk-in'),
    ('ord-00300-00102', 'bk-09f3e-95hj', 'cnc-0100003', 35000, '2021-03-25 10:10:00', 'online'),
    ('ord-00400-00100', 'bk-12a3b-45cd', 'cnc-0100008', 22000, '2021-04-07 09:00:00', 'walk-in'),
    ('ord-00400-00101', 'bk-67e8f-90gh', 'cnc-0100001', 41000, '2021-04-15 13:30:00', 'online'),
    ('ord-00400-00102', 'bk-34i5j-67kl', 'cnc-0100002', 19500, '2021-04-28 17:00:00', 'referral'),
    ('ord-00500-00100', 'bk-89m0n-12op', 'cnc-0100004', 31000, '2021-05-10 11:45:00', 'walk-in'),
    ('ord-00500-00101', 'bk-56q7r-89st', 'cnc-0100005', 28000, '2021-05-19 14:15:00', 'online'),
    ('ord-00500-00102', 'bk-23u4v-56wx', 'cnc-0100003', 16500, '2021-05-26 08:30:00', 'referral'),
    ('ord-00600-00100', 'bk-78y9z-01ab', 'cnc-0100006', 37000, '2021-06-03 10:00:00', 'online'),
    ('ord-00600-00101', 'bk-09f3e-95hj', 'cnc-0100007', 25000, '2021-06-12 16:00:00', 'walk-in'),
    ('ord-00600-00102', 'bk-12a3b-45cd', 'cnc-0100008', 14000, '2021-06-21 09:30:00', 'referral'),
    ('ord-00700-00100', 'bk-67e8f-90gh', 'cnc-0100001', 50000, '2021-07-05 12:00:00', 'online'),
    ('ord-00700-00101', 'bk-34i5j-67kl', 'cnc-0100002', 23000, '2021-07-14 15:00:00', 'walk-in'),
    ('ord-00700-00102', 'bk-89m0n-12op', 'cnc-0100003', 38000, '2021-07-22 10:30:00', 'referral'),
    ('ord-00800-00100', 'bk-56q7r-89st', 'cnc-0100004', 29000, '2021-08-02 09:15:00', 'walk-in'),
    ('ord-00800-00101', 'bk-23u4v-56wx', 'cnc-0100005', 42000, '2021-08-11 14:45:00', 'online'),
    ('ord-00800-00102', 'bk-78y9z-01ab', 'cnc-0100001', 17500, '2021-08-19 11:00:00', 'referral'),
    ('ord-00900-00100', 'bk-09f3e-95hj', 'cnc-0100006', 33000, '2021-09-06 08:00:00', 'online'),
    ('ord-00900-00101', 'bk-12a3b-45cd', 'cnc-0100002', 21000, '2021-09-15 13:00:00', 'walk-in'),
    ('ord-00900-00102', 'bk-67e8f-90gh', 'cnc-0100007', 46000, '2021-09-23 16:30:00', 'referral'),
    ('ord-01000-00100', 'bk-34i5j-67kl', 'cnc-0100008', 26000, '2021-10-04 10:45:00', 'online'),
    ('ord-01000-00101', 'bk-89m0n-12op', 'cnc-0100001', 39000, '2021-10-13 15:15:00', 'walk-in'),
    ('ord-01000-00102', 'bk-56q7r-89st', 'cnc-0100003', 30000, '2021-10-21 09:00:00', 'online'),
    ('ord-01100-00100', 'bk-23u4v-56wx', 'cnc-0100004', 48000, '2021-11-01 12:30:00', 'referral'),
    ('ord-01100-00101', 'bk-78y9z-01ab', 'cnc-0100005', 22000, '2021-11-10 10:00:00', 'walk-in'),
    ('ord-01100-00102', 'bk-09f3e-95hj', 'cnc-0100002', 35000, '2021-11-18 14:00:00', 'online'),
    ('ord-01200-00100', 'bk-12a3b-45cd', 'cnc-0100006', 41000, '2021-12-05 09:45:00', 'online'),
    ('ord-01200-00101', 'bk-67e8f-90gh', 'cnc-0100001', 27500, '2021-12-14 13:15:00', 'walk-in'),
    ('ord-01200-00102', 'bk-34i5j-67kl', 'cnc-0100007', 55000, '2021-12-22 16:00:00', 'referral'),
])

cur.executemany("INSERT INTO expenses VALUES (?,?,?,?,?)", [
    ('exp-0100-00100', 'cnc-0100001', 'First-aid supplies',      5570,  '2021-01-08 07:36:48'),
    ('exp-0100-00101', 'cnc-0100002', 'Equipment maintenance',   8200,  '2021-01-12 10:00:00'),
    ('exp-0100-00102', 'cnc-0100003', 'Staff salaries',         20000,  '2021-01-31 18:00:00'),
    ('exp-0200-00100', 'cnc-0100004', 'Rent',                   12000,  '2021-02-01 09:00:00'),
    ('exp-0200-00101', 'cnc-0100005', 'Medical supplies',        9800,  '2021-02-15 11:30:00'),
    ('exp-0200-00102', 'cnc-0100001', 'Utility bills',           4500,  '2021-02-28 17:00:00'),
    ('exp-0300-00100', 'cnc-0100006', 'Staff salaries',         22000,  '2021-03-31 18:00:00'),
    ('exp-0300-00101', 'cnc-0100007', 'Equipment purchase',     15000,  '2021-03-10 14:00:00'),
    ('exp-0300-00102', 'cnc-0100003', 'Marketing',               7000,  '2021-03-20 10:00:00'),
    ('exp-0400-00100', 'cnc-0100008', 'Rent',                   10000,  '2021-04-01 09:00:00'),
    ('exp-0400-00101', 'cnc-0100001', 'Medical supplies',       11000,  '2021-04-18 12:00:00'),
    ('exp-0400-00102', 'cnc-0100002', 'Staff salaries',         18000,  '2021-04-30 18:00:00'),
    ('exp-0500-00100', 'cnc-0100004', 'Equipment maintenance',   6500,  '2021-05-05 10:00:00'),
    ('exp-0500-00101', 'cnc-0100005', 'Utility bills',           3200,  '2021-05-20 15:00:00'),
    ('exp-0500-00102', 'cnc-0100003', 'Cleaning supplies',       2500,  '2021-05-25 08:00:00'),
    ('exp-0600-00100', 'cnc-0100006', 'Rent',                   14000,  '2021-06-01 09:00:00'),
    ('exp-0600-00101', 'cnc-0100007', 'Staff salaries',         19000,  '2021-06-30 18:00:00'),
    ('exp-0600-00102', 'cnc-0100008', 'Medical supplies',        8500,  '2021-06-15 11:00:00'),
    ('exp-0700-00100', 'cnc-0100001', 'Equipment purchase',     25000,  '2021-07-10 14:00:00'),
    ('exp-0700-00101', 'cnc-0100002', 'Marketing',               9000,  '2021-07-15 10:00:00'),
    ('exp-0700-00102', 'cnc-0100003', 'Utility bills',           4000,  '2021-07-28 17:00:00'),
    ('exp-0800-00100', 'cnc-0100004', 'Staff salaries',         21000,  '2021-08-31 18:00:00'),
    ('exp-0800-00101', 'cnc-0100005', 'Rent',                   13000,  '2021-08-01 09:00:00'),
    ('exp-0800-00102', 'cnc-0100001', 'Cleaning supplies',       2000,  '2021-08-20 08:00:00'),
    ('exp-0900-00100', 'cnc-0100006', 'Medical supplies',       10500,  '2021-09-05 11:00:00'),
    ('exp-0900-00101', 'cnc-0100002', 'Utility bills',           3800,  '2021-09-18 16:00:00'),
    ('exp-0900-00102', 'cnc-0100007', 'Staff salaries',         23000,  '2021-09-30 18:00:00'),
    ('exp-1000-00100', 'cnc-0100008', 'Equipment maintenance',   7200,  '2021-10-08 10:00:00'),
    ('exp-1000-00101', 'cnc-0100001', 'Marketing',               5000,  '2021-10-15 13:00:00'),
    ('exp-1000-00102', 'cnc-0100003', 'Rent',                   11000,  '2021-10-01 09:00:00'),
    ('exp-1100-00100', 'cnc-0100004', 'Medical supplies',       14500,  '2021-11-10 12:00:00'),
    ('exp-1100-00101', 'cnc-0100005', 'Staff salaries',         20000,  '2021-11-30 18:00:00'),
    ('exp-1100-00102', 'cnc-0100002', 'Cleaning supplies',       2800,  '2021-11-22 08:00:00'),
    ('exp-1200-00100', 'cnc-0100006', 'Rent',                   14000,  '2021-12-01 09:00:00'),
    ('exp-1200-00101', 'cnc-0100001', 'Staff salaries',         22000,  '2021-12-31 18:00:00'),
    ('exp-1200-00102', 'cnc-0100007', 'Equipment purchase',     18000,  '2021-12-12 14:00:00'),
])
conn.commit()

print("\n  ✅ Clinic schema created and data inserted successfully!")
print(f"     - clinics: 8 rows | customer: 8 rows | clinic_sales: 36 rows | expenses: 36 rows")


# ══════════════════════════════════════════════════════════════════
# PART B — CLINIC QUERIES
# ══════════════════════════════════════════════════════════════════

# --- Q1: Revenue by sales channel (2021) ---
run("""
SELECT sales_channel,
       SUM(amount) AS total_revenue
FROM   clinic_sales
WHERE  strftime('%Y', datetime) = '2021'
GROUP BY sales_channel
ORDER BY total_revenue DESC
""", "Q1: Revenue by Sales Channel (Year 2021)")

# --- Q2: Top 10 most valuable customers (2021) ---
run("""
SELECT c.uid,
       c.name,
       SUM(cs.amount) AS total_spent
FROM   clinic_sales cs
JOIN   customer c ON cs.uid = c.uid
WHERE  strftime('%Y', cs.datetime) = '2021'
GROUP BY c.uid, c.name
ORDER BY total_spent DESC
LIMIT 10
""", "Q2: Top 10 Most Valuable Customers (Year 2021)")

# --- Q3: Month-wise revenue, expense, profit, status (2021) ---
run("""
WITH monthly_revenue AS (
    SELECT CAST(strftime('%m', datetime) AS INTEGER) AS month_num,
           SUM(amount) AS revenue
    FROM   clinic_sales
    WHERE  strftime('%Y', datetime) = '2021'
    GROUP BY strftime('%m', datetime)
),
monthly_expenses AS (
    SELECT CAST(strftime('%m', datetime) AS INTEGER) AS month_num,
           SUM(amount) AS expense
    FROM   expenses
    WHERE  strftime('%Y', datetime) = '2021'
    GROUP BY strftime('%m', datetime)
)
SELECT r.month_num AS month,
       r.revenue,
       COALESCE(e.expense, 0) AS expense,
       (r.revenue - COALESCE(e.expense, 0)) AS profit,
       CASE
           WHEN (r.revenue - COALESCE(e.expense, 0)) > 0
               THEN 'Profitable'
           ELSE 'Not Profitable'
       END AS status
FROM   monthly_revenue r
LEFT JOIN monthly_expenses e ON r.month_num = e.month_num
ORDER BY r.month_num
""", "Q3: Month-wise Revenue, Expense, Profit & Status (2021)")

# --- Q4: Most profitable clinic per city (Sep 2021) ---
run("""
WITH clinic_revenue AS (
    SELECT cid, SUM(amount) AS revenue
    FROM   clinic_sales
    WHERE  strftime('%Y', datetime) = '2021' AND strftime('%m', datetime) = '09'
    GROUP BY cid
),
clinic_expense AS (
    SELECT cid, SUM(amount) AS expense
    FROM   expenses
    WHERE  strftime('%Y', datetime) = '2021' AND strftime('%m', datetime) = '09'
    GROUP BY cid
),
clinic_profit AS (
    SELECT cl.cid, cl.clinic_name, cl.city, cl.state,
           COALESCE(cr.revenue, 0) AS revenue,
           COALESCE(ce.expense, 0) AS expense,
           (COALESCE(cr.revenue, 0) - COALESCE(ce.expense, 0)) AS profit
    FROM   clinics cl
    LEFT JOIN clinic_revenue cr ON cl.cid = cr.cid
    LEFT JOIN clinic_expense ce ON cl.cid = ce.cid
),
ranked AS (
    SELECT *, RANK() OVER (PARTITION BY city ORDER BY profit DESC) AS rnk
    FROM   clinic_profit
)
SELECT city, cid, clinic_name, revenue, expense, profit
FROM   ranked
WHERE  rnk = 1
ORDER BY city
""", "Q4: Most Profitable Clinic per City (September 2021)")

# --- Q5: Second least profitable clinic per state (Sep 2021) ---
run("""
WITH clinic_revenue AS (
    SELECT cid, SUM(amount) AS revenue
    FROM   clinic_sales
    WHERE  strftime('%Y', datetime) = '2021' AND strftime('%m', datetime) = '09'
    GROUP BY cid
),
clinic_expense AS (
    SELECT cid, SUM(amount) AS expense
    FROM   expenses
    WHERE  strftime('%Y', datetime) = '2021' AND strftime('%m', datetime) = '09'
    GROUP BY cid
),
clinic_profit AS (
    SELECT cl.cid, cl.clinic_name, cl.city, cl.state,
           COALESCE(cr.revenue, 0) AS revenue,
           COALESCE(ce.expense, 0) AS expense,
           (COALESCE(cr.revenue, 0) - COALESCE(ce.expense, 0)) AS profit
    FROM   clinics cl
    LEFT JOIN clinic_revenue cr ON cl.cid = cr.cid
    LEFT JOIN clinic_expense ce ON cl.cid = ce.cid
),
ranked AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY state ORDER BY profit ASC) AS rnk
    FROM   clinic_profit
)
SELECT state, cid, clinic_name, city, revenue, expense, profit
FROM   ranked
WHERE  rnk = 2
ORDER BY state
""", "Q5: Second Least Profitable Clinic per State (September 2021)")


# ══════════════════════════════════════════════════════════════════
print("\n\n" + "█" * 70)
print("  ALL QUERIES EXECUTED SUCCESSFULLY ✅")
print("█" * 70 + "\n")

conn.close()
