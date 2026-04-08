-- ============================================================
-- Hotel Management System - Schema Setup & Sample Data
-- ============================================================

-- Drop tables if they exist (for re-runs)
DROP TABLE IF EXISTS booking_commercials;
DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS items;
DROP TABLE IF EXISTS users;

-- ============================================================
-- 1. USERS TABLE
-- ============================================================
CREATE TABLE users (
    user_id         VARCHAR(50) PRIMARY KEY,
    name            VARCHAR(100) NOT NULL,
    phone_number    VARCHAR(15),
    mail_id         VARCHAR(100),
    billing_address VARCHAR(255)
);

INSERT INTO users (user_id, name, phone_number, mail_id, billing_address) VALUES
('21wrcxuy-67erfn', 'John Doe',    '9700000001', 'john.doe@example.com',    'XX, Street Y, ABC City'),
('34hjkl98-ab12cd', 'Jane Smith',  '9700000002', 'jane.smith@example.com',  '12, Main Rd, XYZ Town'),
('56mnop34-ef56gh', 'Alice Brown', '9700000003', 'alice.brown@example.com', '45, Park Ave, DEF City'),
('78qrst56-ij78kl', 'Bob Wilson',  '9700000004', 'bob.wilson@example.com',  '78, Lake St, GHI Town'),
('90uvwx78-mn90op', 'Carol Davis', '9700000005', 'carol.davis@example.com', '90, Hill Rd, JKL City');

-- ============================================================
-- 2. ITEMS TABLE
-- ============================================================
CREATE TABLE items (
    item_id     VARCHAR(50) PRIMARY KEY,
    item_name   VARCHAR(100) NOT NULL,
    item_rate   DECIMAL(10, 2) NOT NULL
);

INSERT INTO items (item_id, item_name, item_rate) VALUES
('itm-a9e8-q8fu',  'Tawa Paratha',   18.00),
('itm-a07vh-aer8', 'Mix Veg',        89.00),
('itm-w978-23u4',  'Butter Naan',    25.00),
('itm-b3k9-r7f2',  'Paneer Tikka',  150.00),
('itm-c5m1-t9h4',  'Dal Makhani',   120.00),
('itm-d7o3-v1j6',  'Chicken Biryani',200.00),
('itm-e9q5-x3l8',  'Masala Chai',    30.00),
('itm-f1s7-z5n0',  'Cold Coffee',    80.00);

-- ============================================================
-- 3. BOOKINGS TABLE
-- ============================================================
CREATE TABLE bookings (
    booking_id   VARCHAR(50) PRIMARY KEY,
    booking_date DATETIME NOT NULL,
    room_no      VARCHAR(50) NOT NULL,
    user_id      VARCHAR(50) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

INSERT INTO bookings (booking_id, booking_date, room_no, user_id) VALUES
-- User: John Doe (multiple bookings)
('bk-09f3e-95hj', '2021-09-23 07:36:48', 'rm-bhf9-aerjn', '21wrcxuy-67erfn'),
('bk-a1b2c-d3e4', '2021-11-05 14:20:00', 'rm-c4d5-f6g7',  '21wrcxuy-67erfn'),
('bk-f5g6h-i7j8', '2021-11-18 09:15:30', 'rm-h8i9-j0k1',  '21wrcxuy-67erfn'),

-- User: Jane Smith
('bk-k1l2m-n3o4', '2021-10-12 11:00:00', 'rm-l2m3-n4o5',  '34hjkl98-ab12cd'),
('bk-p5q6r-s7t8', '2021-11-22 16:45:00', 'rm-p6q7-r8s9',  '34hjkl98-ab12cd'),

-- User: Alice Brown
('bk-u9v0w-x1y2', '2021-08-01 08:30:00', 'rm-t0u1-v2w3',  '56mnop34-ef56gh'),
('bk-z3a4b-c5d6', '2021-10-25 13:10:00', 'rm-x4y5-z6a7',  '56mnop34-ef56gh'),

-- User: Bob Wilson
('bk-e7f8g-h9i0', '2021-11-03 10:00:00', 'rm-b8c9-d0e1',  '78qrst56-ij78kl'),

-- User: Carol Davis
('bk-q034-q4o',   '2021-09-23 08:00:00', 'rm-f2g3-h4i5',  '90uvwx78-mn90op'),
('bk-j1k2l-m3n4', '2021-12-15 17:30:00', 'rm-j6k7-l8m9',  '90uvwx78-mn90op');

-- ============================================================
-- 4. BOOKING_COMMERCIALS TABLE
-- ============================================================
CREATE TABLE booking_commercials (
    id              VARCHAR(50) PRIMARY KEY,
    booking_id      VARCHAR(50) NOT NULL,
    bill_id         VARCHAR(50) NOT NULL,
    bill_date       DATETIME NOT NULL,
    item_id         VARCHAR(50) NOT NULL,
    item_quantity   DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id),
    FOREIGN KEY (item_id) REFERENCES items(item_id)
);

INSERT INTO booking_commercials (id, booking_id, bill_id, bill_date, item_id, item_quantity) VALUES
-- Booking: bk-09f3e-95hj (Sep 2021, John Doe)
('q34r-3q4o8-q34u',  'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a9e8-q8fu',  3),
('q3o4-ahf32-o2u4',  'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a07vh-aer8', 1),
('134lr-oyfo8-3qk4', 'bk-09f3e-95hj', 'bl-34qhd-r7h8', '2021-09-23 12:05:37', 'itm-w978-23u4',  0.5),

-- Booking: bk-a1b2c-d3e4 (Nov 2021, John Doe)
('bc01-nov-001', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-b3k9-r7f2',  2),
('bc01-nov-002', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-c5m1-t9h4',  1),
('bc01-nov-003', 'bk-a1b2c-d3e4', 'bl-nov-jd-01', '2021-11-05 18:30:00', 'itm-e9q5-x3l8',  3),

-- Booking: bk-f5g6h-i7j8 (Nov 2021, John Doe)
('bc02-nov-001', 'bk-f5g6h-i7j8', 'bl-nov-jd-02', '2021-11-18 20:00:00', 'itm-d7o3-v1j6',  4),
('bc02-nov-002', 'bk-f5g6h-i7j8', 'bl-nov-jd-02', '2021-11-18 20:00:00', 'itm-f1s7-z5n0',  2),

-- Booking: bk-k1l2m-n3o4 (Oct 2021, Jane Smith)
('bc03-oct-001', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-b3k9-r7f2',  5),
('bc03-oct-002', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-c5m1-t9h4',  3),
('bc03-oct-003', 'bk-k1l2m-n3o4', 'bl-oct-js-01', '2021-10-12 19:45:00', 'itm-a9e8-q8fu',  2),

-- Booking: bk-p5q6r-s7t8 (Nov 2021, Jane Smith)
('bc04-nov-001', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-d7o3-v1j6',  3),
('bc04-nov-002', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-b3k9-r7f2',  1),
('bc04-nov-003', 'bk-p5q6r-s7t8', 'bl-nov-js-01', '2021-11-22 21:00:00', 'itm-e9q5-x3l8',  2),

-- Booking: bk-u9v0w-x1y2 (Aug 2021, Alice Brown)
('bc05-aug-001', 'bk-u9v0w-x1y2', 'bl-aug-ab-01', '2021-08-01 10:00:00', 'itm-a9e8-q8fu',  10),
('bc05-aug-002', 'bk-u9v0w-x1y2', 'bl-aug-ab-01', '2021-08-01 10:00:00', 'itm-f1s7-z5n0',  5),

-- Booking: bk-z3a4b-c5d6 (Oct 2021, Alice Brown)
('bc06-oct-001', 'bk-z3a4b-c5d6', 'bl-oct-ab-01', '2021-10-25 14:30:00', 'itm-e9q5-x3l8',  4),
('bc06-oct-002', 'bk-z3a4b-c5d6', 'bl-oct-ab-01', '2021-10-25 14:30:00', 'itm-w978-23u4',  2),

-- Booking: bk-e7f8g-h9i0 (Nov 2021, Bob Wilson)
('bc07-nov-001', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-d7o3-v1j6',  6),
('bc07-nov-002', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-c5m1-t9h4',  2),
('bc07-nov-003', 'bk-e7f8g-h9i0', 'bl-nov-bw-01', '2021-11-03 12:00:00', 'itm-a07vh-aer8', 3),

-- Booking: bk-q034-q4o (Sep 2021, Carol Davis)
('34qj-k3q4h-q34k', 'bk-q034-q4o', 'bl-sep-cd-01', '2021-09-23 09:00:00', 'itm-b3k9-r7f2', 1),
('34qj-k3q4h-q34m', 'bk-q034-q4o', 'bl-sep-cd-01', '2021-09-23 09:00:00', 'itm-c5m1-t9h4', 2),

-- Booking: bk-j1k2l-m3n4 (Dec 2021, Carol Davis)
('bc08-dec-001', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-d7o3-v1j6',  2),
('bc08-dec-002', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-b3k9-r7f2',  3),
('bc08-dec-003', 'bk-j1k2l-m3n4', 'bl-dec-cd-01', '2021-12-15 19:00:00', 'itm-e9q5-x3l8',  1);
