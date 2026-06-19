-- Birth Rate Analysis - India
-- MySQL Database Schema
-- Designed for efficient querying and analysis of 50,000+ birth records

CREATE DATABASE IF NOT EXISTS birth_rate_analysis;
USE birth_rate_analysis;

-- Regions table: Groups states into geographic regions
CREATE TABLE regions (
    region_id   INT PRIMARY KEY,
    region_name VARCHAR(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- States table: Indian states and union territories with population
CREATE TABLE states (
    state_id   INT PRIMARY KEY,
    state_name VARCHAR(100) NOT NULL,
    region_id  INT NOT NULL,
    population BIGINT NOT NULL,
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE INDEX idx_states_region ON states(region_id);

-- Districts table: Districts within each state
CREATE TABLE districts (
    district_id   INT PRIMARY KEY,
    district_name VARCHAR(100) NOT NULL,
    state_id      INT NOT NULL,
    population    BIGINT NOT NULL,
    FOREIGN KEY (state_id) REFERENCES states(state_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE INDEX idx_districts_state ON districts(state_id);

-- Births table: Core fact table with daily/monthly birth counts
-- Partitioned and indexed for analytical queries
CREATE TABLE births (
    birth_id    INT PRIMARY KEY AUTO_INCREMENT,
    state_id    INT NOT NULL,
    district_id INT NOT NULL,
    year        INT NOT NULL,
    month       INT NOT NULL,
    gender      ENUM('M', 'F') NOT NULL,
    urban_rural ENUM('Urban', 'Rural') NOT NULL,
    birth_count INT NOT NULL,
    FOREIGN KEY (state_id) REFERENCES states(state_id),
    FOREIGN KEY (district_id) REFERENCES districts(district_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Composite indexes for common query patterns
CREATE INDEX idx_births_year    ON births(year);
CREATE INDEX idx_births_state   ON births(state_id);
CREATE INDEX idx_births_gender  ON births(gender);
CREATE INDEX idx_births_yr_mo   ON births(year, month);
CREATE INDEX idx_births_state_yr ON births(state_id, year);

-- Sample analytical queries for reference

-- 1. Total births by year and gender (aggregation + pivot)
SELECT year, gender, SUM(birth_count) AS total_births
FROM births
GROUP BY year, gender
ORDER BY year, gender;

-- 2. Births by region using JOIN
SELECT r.region_name, b.year, SUM(b.birth_count) AS total_births
FROM births b
JOIN states s ON b.state_id = s.state_id
JOIN regions r ON s.region_id = r.region_id
GROUP BY r.region_name, b.year
ORDER BY r.region_name, b.year;

-- 3. CTE: Year-over-year growth rate per state
WITH yearly_totals AS (
    SELECT state_id, year, SUM(birth_count) AS total_births
    FROM births
    GROUP BY state_id, year
),
growth_rates AS (
    SELECT
        state_id,
        year,
        total_births,
        LAG(total_births) OVER (PARTITION BY state_id ORDER BY year) AS prev_year_births,
        ROUND(
            (total_births - LAG(total_births) OVER (PARTITION BY state_id ORDER BY year))
            / LAG(total_births) OVER (PARTITION BY state_id ORDER BY year) * 100,
            2
        ) AS yoy_growth_pct
    FROM yearly_totals
)
SELECT
    s.state_name,
    gr.year,
    gr.total_births,
    gr.prev_year_births,
    gr.yoy_growth_pct
FROM growth_rates gr
JOIN states s ON gr.state_id = s.state_id
ORDER BY gr.yoy_growth_pct;

-- 4. Window function: Rank states by annual birth count
SELECT
    s.state_name,
    b.year,
    SUM(b.birth_count) AS total_births,
    RANK() OVER (PARTITION BY b.year ORDER BY SUM(b.birth_count) DESC) AS rank_within_year
FROM births b
JOIN states s ON b.state_id = s.state_id
GROUP BY s.state_name, b.year
ORDER BY b.year, rank_within_year;

-- 5. Window function: Running total of births per state over years
SELECT
    s.state_name,
    b.year,
    SUM(b.birth_count) AS yearly_births,
    SUM(SUM(b.birth_count)) OVER (
        PARTITION BY b.state_id ORDER BY b.year
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_births
FROM births b
JOIN states s ON b.state_id = s.state_id
GROUP BY s.state_name, b.state_id, b.year
ORDER BY s.state_name, b.year;

-- 6. CTE: Moving average (3-year) for birth trends
WITH yearly_state AS (
    SELECT state_id, year, SUM(birth_count) AS total_births
    FROM births GROUP BY state_id, year
)
SELECT
    s.state_name,
    ys.year,
    ys.total_births,
    ROUND(AVG(ys.total_births) OVER (
        PARTITION BY ys.state_id ORDER BY ys.year
        ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING
    )) AS moving_avg_3yr
FROM yearly_state ys
JOIN states s ON ys.state_id = s.state_id
ORDER BY s.state_name, ys.year;
