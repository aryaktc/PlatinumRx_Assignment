# PlatinumRx Data Analyst Assignment

## Overview

This repository contains solutions for the PlatinumRx Data Analyst assessment, covering three core areas:
- **SQL Proficiency** — Schema design and analytical queries
- **Spreadsheet Proficiency** — Data lookup and time-based analysis
- **Python Proficiency** — Scripting for data conversion and string manipulation

---

## Project Structure

```
Data_Analyst_Assignment/
│
├── SQL/
│   ├── 01_Hotel_Schema_Setup.sql      # Hotel system tables & sample data
│   ├── 02_Hotel_Queries.sql           # Solutions for Part A (Q1–Q5)
│   ├── 03_Clinic_Schema_Setup.sql     # Clinic system tables & sample data
│   └── 04_Clinic_Queries.sql          # Solutions for Part B (Q1–Q5)
│
├── Spreadsheets/
│   ├── Ticket_Analysis.xlsx           # Workbook with formulas & analysis
│   └── generate_ticket_analysis.py    # Script used to generate the workbook
│
├── Python/
│   ├── 01_Time_Converter.py           # Minutes → human-readable converter
│   └── 02_Remove_Duplicates.py        # Remove duplicate characters (loop)
│
└── README.md                          # This file
```

---

## Phase 1: SQL Proficiency

### Part A — Hotel Management System

| # | Question | Key Technique |
|---|----------|---------------|
| 1 | Last booked room per user | Correlated subquery with `MAX(booking_date)` |
| 2 | Total billing for Nov 2021 bookings | Multi-table `JOIN` + `SUM(qty × rate)` |
| 3 | Oct 2021 bills > ₹1000 | `GROUP BY bill_id` + `HAVING` clause |
| 4 | Most & least ordered item per month | CTE + `RANK()` window function |
| 5 | Customer with 2nd highest bill per month | CTE + `DENSE_RANK()` window function |

**Schema:** `users`, `bookings`, `booking_commercials`, `items`

### Part B — Clinic Management System

| # | Question | Key Technique |
|---|----------|---------------|
| 1 | Revenue by sales channel | `GROUP BY sales_channel` + `SUM(amount)` |
| 2 | Top 10 most valuable customers | `JOIN` + `ORDER BY total_spent DESC` + `LIMIT 10` |
| 3 | Monthly revenue, expense, profit, status | Two CTEs (revenue & expense) joined by month |
| 4 | Most profitable clinic per city | CTE + `RANK()` partitioned by city |
| 5 | 2nd least profitable clinic per state | CTE + `DENSE_RANK()` partitioned by state (ASC) |

**Schema:** `clinics`, `customer`, `clinic_sales`, `expenses`

### How to Run

1. Open MySQL Workbench / PostgreSQL / any SQL IDE
2. Execute `01_Hotel_Schema_Setup.sql` → then `02_Hotel_Queries.sql`
3. Execute `03_Clinic_Schema_Setup.sql` → then `04_Clinic_Queries.sql`

> **Note:** Queries use MySQL syntax (`YEAR()`, `MONTH()`, `LIMIT`). For PostgreSQL, use `EXTRACT(YEAR FROM ...)` and `LIMIT` works the same.

---

## Phase 2: Spreadsheet Proficiency

### Question 1 — Populate `ticket_created_at`

**Approach:** Use `INDEX-MATCH` (instead of VLOOKUP) because the lookup key (`cms_id`) is not in the leftmost column of the ticket sheet.

```
=IFERROR(INDEX(ticket!B:B, MATCH(A2, ticket!E:E, 0)), "Not Found")
```

- `MATCH(A2, ticket!E:E, 0)` → Finds the row where `cms_id` matches
- `INDEX(ticket!B:B, ...)` → Returns the `created_at` value from that row
- `IFERROR(...)` → Gracefully handles missing matches

### Question 2a — Same Day (Created & Closed)

**Helper column** on ticket sheet:
```
=INT(B2)=INT(C2)
```
`INT()` strips the time portion → compares calendar dates only.

**COUNTIFS** on analysis sheet:
```
=COUNTIFS(ticket!D:D, A2, ticket!F:F, TRUE)
```

### Question 2b — Same Hour of Same Day

**Helper column** on ticket sheet:
```
=AND(F2, HOUR(B2)=HOUR(C2))
```
Checks both same day AND same hour.

**COUNTIFS** on analysis sheet:
```
=COUNTIFS(ticket!D:D, A2, ticket!G:G, TRUE)
```

### Workbook Sheets

| Sheet | Purpose |
|-------|---------|
| `ticket` | Raw ticket data + helper columns (same_day, same_hour) |
| `feedbacks` | Feedback data with INDEX-MATCH formula in column D |
| `outlet_analysis` | COUNTIFS results per outlet |
| `Solution_Notes` | Detailed explanation of all formulas |

---

## Phase 3: Python Proficiency

### Script 1 — Time Converter (`01_Time_Converter.py`)

Converts integer minutes to human-readable format using integer division and modulo.

```
Input:  130  →  Output: "2 hrs 10 minutes"
Input:  110  →  Output: "1 hr 50 minutes"
Input:   60  →  Output: "1 hr 0 minutes"
```

**Logic:**
- `hours = total_minutes // 60`
- `remaining = total_minutes % 60`
- Handles singular/plural ("hr" vs "hrs", "minute" vs "minutes")

### Script 2 — Remove Duplicates (`02_Remove_Duplicates.py`)

Removes duplicate characters from a string using a `for` loop.

```
Input:  "programming"    →  Output: "progamin"
Input:  "hello world"    →  Output: "helo wrd"
```

**Logic:**
- Iterates through each character
- Checks if it already exists in the result string
- Appends only if it's a new character (preserves first occurrence)

### How to Run

```bash
python Python/01_Time_Converter.py
python Python/02_Remove_Duplicates.py
```

Both scripts include pre-defined test cases and an interactive mode.

---

## Assumptions

1. **SQL Dialect:** Queries are written for MySQL 8.0+ (supports CTEs and window functions). Minor adjustments needed for PostgreSQL/SQL Server.
2. **Sample Data:** Extended beyond the PDF examples to thoroughly test all queries (multiple users, months, items).
3. **Bill Amount (Q3):** Calculated as `SUM(item_quantity × item_rate)` per `bill_id`.
4. **Most Valuable Customer (Clinic Q2):** Defined as the customer with the highest total spending across all transactions.
5. **Profit Calculation (Clinic Q3):** `Profit = Total Revenue − Total Expenses` per month.

---

## Tools Used

- **SQL:** MySQL 8.0+ compatible syntax
- **Spreadsheets:** Microsoft Excel / Google Sheets (openpyxl used for generation)
- **Python:** Python 3.x (standard library only, no external dependencies)
