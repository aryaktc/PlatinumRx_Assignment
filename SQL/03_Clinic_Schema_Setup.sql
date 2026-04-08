-- ============================================================
-- Clinic Management System - Schema Setup & Sample Data
-- ============================================================

-- Drop tables if they exist (for re-runs)
DROP TABLE IF EXISTS expenses;
DROP TABLE IF EXISTS clinic_sales;
DROP TABLE IF EXISTS customer;
DROP TABLE IF EXISTS clinics;

-- ============================================================
-- 1. CLINICS TABLE
-- ============================================================
CREATE TABLE clinics (
    cid         VARCHAR(50) PRIMARY KEY,
    clinic_name VARCHAR(100) NOT NULL,
    city        VARCHAR(100),
    state       VARCHAR(100),
    country     VARCHAR(100)
);

INSERT INTO clinics (cid, clinic_name, city, state, country) VALUES
('cnc-0100001', 'HealthFirst Clinic',   'Mumbai',    'Maharashtra',  'India'),
('cnc-0100002', 'CareWell Clinic',      'Pune',      'Maharashtra',  'India'),
('cnc-0100003', 'MediCure Clinic',      'Bangalore', 'Karnataka',    'India'),
('cnc-0100004', 'WellLife Clinic',      'Mysore',    'Karnataka',    'India'),
('cnc-0100005', 'PrimeCare Clinic',     'Chennai',   'Tamil Nadu',   'India'),
('cnc-0100006', 'VitalCare Clinic',     'Coimbatore','Tamil Nadu',   'India'),
('cnc-0100007', 'TrustMed Clinic',      'Delhi',     'Delhi',        'India'),
('cnc-0100008', 'GreenLife Clinic',     'Noida',     'Uttar Pradesh','India');

-- ============================================================
-- 2. CUSTOMER TABLE
-- ============================================================
CREATE TABLE customer (
    uid    VARCHAR(50) PRIMARY KEY,
    name   VARCHAR(100) NOT NULL,
    mobile VARCHAR(15)
);

INSERT INTO customer (uid, name, mobile) VALUES
('bk-09f3e-95hj', 'Jon Doe',       '9700000001'),
('bk-12a3b-45cd', 'Sara Connor',   '9700000002'),
('bk-67e8f-90gh', 'Mike Ross',     '9700000003'),
('bk-34i5j-67kl', 'Rachel Green',  '9700000004'),
('bk-89m0n-12op', 'David Warner',  '9700000005'),
('bk-56q7r-89st', 'Emily Clark',   '9700000006'),
('bk-23u4v-56wx', 'Chris Evans',   '9700000007'),
('bk-78y9z-01ab', 'Natasha Roy',   '9700000008');

-- ============================================================
-- 3. CLINIC_SALES TABLE
-- ============================================================
CREATE TABLE clinic_sales (
    oid            VARCHAR(50) PRIMARY KEY,
    uid            VARCHAR(50) NOT NULL,
    cid            VARCHAR(50) NOT NULL,
    amount         DECIMAL(12, 2) NOT NULL,
    datetime       DATETIME NOT NULL,
    sales_channel  VARCHAR(50) NOT NULL,
    FOREIGN KEY (uid) REFERENCES customer(uid),
    FOREIGN KEY (cid) REFERENCES clinics(cid)
);

INSERT INTO clinic_sales (oid, uid, cid, amount, datetime, sales_channel) VALUES
-- January 2021
('ord-00100-00100', 'bk-09f3e-95hj', 'cnc-0100001', 24999, '2021-01-10 10:30:00', 'online'),
('ord-00100-00101', 'bk-12a3b-45cd', 'cnc-0100002', 15000, '2021-01-15 14:00:00', 'walk-in'),
('ord-00100-00102', 'bk-67e8f-90gh', 'cnc-0100003', 32000, '2021-01-20 09:15:00', 'referral'),

-- February 2021
('ord-00200-00100', 'bk-34i5j-67kl', 'cnc-0100004', 18500, '2021-02-05 11:00:00', 'online'),
('ord-00200-00101', 'bk-89m0n-12op', 'cnc-0100005', 27500, '2021-02-14 16:30:00', 'walk-in'),
('ord-00200-00102', 'bk-56q7r-89st', 'cnc-0100001', 12000, '2021-02-22 08:45:00', 'online'),

-- March 2021
('ord-00300-00100', 'bk-23u4v-56wx', 'cnc-0100006', 45000, '2021-03-03 12:00:00', 'referral'),
('ord-00300-00101', 'bk-78y9z-01ab', 'cnc-0100007', 20000, '2021-03-18 15:20:00', 'walk-in'),
('ord-00300-00102', 'bk-09f3e-95hj', 'cnc-0100003', 35000, '2021-03-25 10:10:00', 'online'),

-- April 2021
('ord-00400-00100', 'bk-12a3b-45cd', 'cnc-0100008', 22000, '2021-04-07 09:00:00', 'walk-in'),
('ord-00400-00101', 'bk-67e8f-90gh', 'cnc-0100001', 41000, '2021-04-15 13:30:00', 'online'),
('ord-00400-00102', 'bk-34i5j-67kl', 'cnc-0100002', 19500, '2021-04-28 17:00:00', 'referral'),

-- May 2021
('ord-00500-00100', 'bk-89m0n-12op', 'cnc-0100004', 31000, '2021-05-10 11:45:00', 'walk-in'),
('ord-00500-00101', 'bk-56q7r-89st', 'cnc-0100005', 28000, '2021-05-19 14:15:00', 'online'),
('ord-00500-00102', 'bk-23u4v-56wx', 'cnc-0100003', 16500, '2021-05-26 08:30:00', 'referral'),

-- June 2021
('ord-00600-00100', 'bk-78y9z-01ab', 'cnc-0100006', 37000, '2021-06-03 10:00:00', 'online'),
('ord-00600-00101', 'bk-09f3e-95hj', 'cnc-0100007', 25000, '2021-06-12 16:00:00', 'walk-in'),
('ord-00600-00102', 'bk-12a3b-45cd', 'cnc-0100008', 14000, '2021-06-21 09:30:00', 'referral'),

-- July 2021
('ord-00700-00100', 'bk-67e8f-90gh', 'cnc-0100001', 50000, '2021-07-05 12:00:00', 'online'),
('ord-00700-00101', 'bk-34i5j-67kl', 'cnc-0100002', 23000, '2021-07-14 15:00:00', 'walk-in'),
('ord-00700-00102', 'bk-89m0n-12op', 'cnc-0100003', 38000, '2021-07-22 10:30:00', 'referral'),

-- August 2021
('ord-00800-00100', 'bk-56q7r-89st', 'cnc-0100004', 29000, '2021-08-02 09:15:00', 'walk-in'),
('ord-00800-00101', 'bk-23u4v-56wx', 'cnc-0100005', 42000, '2021-08-11 14:45:00', 'online'),
('ord-00800-00102', 'bk-78y9z-01ab', 'cnc-0100001', 17500, '2021-08-19 11:00:00', 'referral'),

-- September 2021
('ord-00900-00100', 'bk-09f3e-95hj', 'cnc-0100006', 33000, '2021-09-06 08:00:00', 'online'),
('ord-00900-00101', 'bk-12a3b-45cd', 'cnc-0100002', 21000, '2021-09-15 13:00:00', 'walk-in'),
('ord-00900-00102', 'bk-67e8f-90gh', 'cnc-0100007', 46000, '2021-09-23 16:30:00', 'referral'),

-- October 2021
('ord-01000-00100', 'bk-34i5j-67kl', 'cnc-0100008', 26000, '2021-10-04 10:45:00', 'online'),
('ord-01000-00101', 'bk-89m0n-12op', 'cnc-0100001', 39000, '2021-10-13 15:15:00', 'walk-in'),
('ord-01000-00102', 'bk-56q7r-89st', 'cnc-0100003', 30000, '2021-10-21 09:00:00', 'online'),

-- November 2021
('ord-01100-00100', 'bk-23u4v-56wx', 'cnc-0100004', 48000, '2021-11-01 12:30:00', 'referral'),
('ord-01100-00101', 'bk-78y9z-01ab', 'cnc-0100005', 22000, '2021-11-10 10:00:00', 'walk-in'),
('ord-01100-00102', 'bk-09f3e-95hj', 'cnc-0100002', 35000, '2021-11-18 14:00:00', 'online'),

-- December 2021
('ord-01200-00100', 'bk-12a3b-45cd', 'cnc-0100006', 41000, '2021-12-05 09:45:00', 'online'),
('ord-01200-00101', 'bk-67e8f-90gh', 'cnc-0100001', 27500, '2021-12-14 13:15:00', 'walk-in'),
('ord-01200-00102', 'bk-34i5j-67kl', 'cnc-0100007', 55000, '2021-12-22 16:00:00', 'referral');

-- ============================================================
-- 4. EXPENSES TABLE
-- ============================================================
CREATE TABLE expenses (
    eid         VARCHAR(50) PRIMARY KEY,
    cid         VARCHAR(50) NOT NULL,
    description VARCHAR(255),
    amount      DECIMAL(12, 2) NOT NULL,
    datetime    DATETIME NOT NULL,
    FOREIGN KEY (cid) REFERENCES clinics(cid)
);

INSERT INTO expenses (eid, cid, description, amount, datetime) VALUES
-- January 2021
('exp-0100-00100', 'cnc-0100001', 'First-aid supplies',      5570, '2021-01-08 07:36:48'),
('exp-0100-00101', 'cnc-0100002', 'Equipment maintenance',   8200, '2021-01-12 10:00:00'),
('exp-0100-00102', 'cnc-0100003', 'Staff salaries',         20000, '2021-01-31 18:00:00'),

-- February 2021
('exp-0200-00100', 'cnc-0100004', 'Rent',                   12000, '2021-02-01 09:00:00'),
('exp-0200-00101', 'cnc-0100005', 'Medical supplies',         9800, '2021-02-15 11:30:00'),
('exp-0200-00102', 'cnc-0100001', 'Utility bills',            4500, '2021-02-28 17:00:00'),

-- March 2021
('exp-0300-00100', 'cnc-0100006', 'Staff salaries',         22000, '2021-03-31 18:00:00'),
('exp-0300-00101', 'cnc-0100007', 'Equipment purchase',     15000, '2021-03-10 14:00:00'),
('exp-0300-00102', 'cnc-0100003', 'Marketing',               7000, '2021-03-20 10:00:00'),

-- April 2021
('exp-0400-00100', 'cnc-0100008', 'Rent',                   10000, '2021-04-01 09:00:00'),
('exp-0400-00101', 'cnc-0100001', 'Medical supplies',       11000, '2021-04-18 12:00:00'),
('exp-0400-00102', 'cnc-0100002', 'Staff salaries',         18000, '2021-04-30 18:00:00'),

-- May 2021
('exp-0500-00100', 'cnc-0100004', 'Equipment maintenance',   6500, '2021-05-05 10:00:00'),
('exp-0500-00101', 'cnc-0100005', 'Utility bills',            3200, '2021-05-20 15:00:00'),
('exp-0500-00102', 'cnc-0100003', 'Cleaning supplies',        2500, '2021-05-25 08:00:00'),

-- June 2021
('exp-0600-00100', 'cnc-0100006', 'Rent',                   14000, '2021-06-01 09:00:00'),
('exp-0600-00101', 'cnc-0100007', 'Staff salaries',         19000, '2021-06-30 18:00:00'),
('exp-0600-00102', 'cnc-0100008', 'Medical supplies',         8500, '2021-06-15 11:00:00'),

-- July 2021
('exp-0700-00100', 'cnc-0100001', 'Equipment purchase',     25000, '2021-07-10 14:00:00'),
('exp-0700-00101', 'cnc-0100002', 'Marketing',               9000, '2021-07-15 10:00:00'),
('exp-0700-00102', 'cnc-0100003', 'Utility bills',            4000, '2021-07-28 17:00:00'),

-- August 2021
('exp-0800-00100', 'cnc-0100004', 'Staff salaries',         21000, '2021-08-31 18:00:00'),
('exp-0800-00101', 'cnc-0100005', 'Rent',                   13000, '2021-08-01 09:00:00'),
('exp-0800-00102', 'cnc-0100001', 'Cleaning supplies',        2000, '2021-08-20 08:00:00'),

-- September 2021
('exp-0900-00100', 'cnc-0100006', 'Medical supplies',       10500, '2021-09-05 11:00:00'),
('exp-0900-00101', 'cnc-0100002', 'Utility bills',            3800, '2021-09-18 16:00:00'),
('exp-0900-00102', 'cnc-0100007', 'Staff salaries',         23000, '2021-09-30 18:00:00'),

-- October 2021
('exp-1000-00100', 'cnc-0100008', 'Equipment maintenance',   7200, '2021-10-08 10:00:00'),
('exp-1000-00101', 'cnc-0100001', 'Marketing',               5000, '2021-10-15 13:00:00'),
('exp-1000-00102', 'cnc-0100003', 'Rent',                   11000, '2021-10-01 09:00:00'),

-- November 2021
('exp-1100-00100', 'cnc-0100004', 'Medical supplies',       14500, '2021-11-10 12:00:00'),
('exp-1100-00101', 'cnc-0100005', 'Staff salaries',         20000, '2021-11-30 18:00:00'),
('exp-1100-00102', 'cnc-0100002', 'Cleaning supplies',        2800, '2021-11-22 08:00:00'),

-- December 2021
('exp-1200-00100', 'cnc-0100006', 'Rent',                   14000, '2021-12-01 09:00:00'),
('exp-1200-00101', 'cnc-0100001', 'Staff salaries',         22000, '2021-12-31 18:00:00'),
('exp-1200-00102', 'cnc-0100007', 'Equipment purchase',     18000, '2021-12-12 14:00:00');
