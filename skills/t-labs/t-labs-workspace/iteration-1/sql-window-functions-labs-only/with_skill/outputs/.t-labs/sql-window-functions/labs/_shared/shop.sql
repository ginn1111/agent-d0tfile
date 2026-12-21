-- Tiny, deterministic dataset used by every lab.
-- Loaded into a fresh in-memory SQLite database by run.py and every check.py.

CREATE TABLE sales (
  sale_id   INTEGER PRIMARY KEY,
  sale_date TEXT    NOT NULL,   -- ISO date, sorts correctly as text
  region    TEXT    NOT NULL,
  rep       TEXT    NOT NULL,
  amount    INTEGER NOT NULL
);

INSERT INTO sales (sale_id, sale_date, region, rep, amount) VALUES
  (1,  '2024-03-01', 'North', 'Ana',  120),
  (2,  '2024-03-01', 'South', 'Ben',  200),
  (3,  '2024-03-02', 'North', 'Cara', 300),
  (4,  '2024-03-02', 'West',  'Dev',  150),
  (5,  '2024-03-03', 'South', 'Ben',  200),
  (6,  '2024-03-03', 'North', 'Ana',  300),
  (7,  '2024-03-04', 'West',  'Eli',   90),
  (8,  '2024-03-04', 'South', 'Fay',  350),
  (9,  '2024-03-05', 'North', 'Cara',  80),
  (10, '2024-03-05', 'West',  'Dev',  150),
  (11, '2024-03-06', 'South', 'Fay',  120),
  (12, '2024-03-06', 'West',  'Eli',  400),
  (13, '2024-03-07', 'North', 'Ana',  210),
  (14, '2024-03-07', 'South', 'Ben',   75);

CREATE TABLE daily_revenue (
  day     TEXT PRIMARY KEY,       -- one row per day, no gaps
  revenue INTEGER NOT NULL
);

INSERT INTO daily_revenue (day, revenue) VALUES
  ('2024-03-01', 500),
  ('2024-03-02', 420),
  ('2024-03-03', 610),
  ('2024-03-04', 380),
  ('2024-03-05', 450),
  ('2024-03-06', 700),
  ('2024-03-07', 520),
  ('2024-03-08', 300),
  ('2024-03-09', 640),
  ('2024-03-10', 590);

-- A change log: every time a customer's record changed, a new row was added.
CREATE TABLE customer_updates (
  customer_id INTEGER NOT NULL,
  updated_at  TEXT    NOT NULL,
  email       TEXT    NOT NULL,
  plan        TEXT    NOT NULL
);

INSERT INTO customer_updates (customer_id, updated_at, email, plan) VALUES
  (101, '2024-01-05', 'a@old.example', 'free'),
  (101, '2024-02-10', 'a@new.example', 'free'),
  (101, '2024-03-01', 'a@new.example', 'pro'),
  (102, '2024-01-20', 'b@example.com', 'pro'),
  (103, '2024-01-02', 'c@example.com', 'free'),
  (103, '2024-02-28', 'c@example.com', 'team'),
  (104, '2024-02-14', 'd@old.example', 'free'),
  (104, '2024-03-03', 'd@new.example', 'free');
