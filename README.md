# Birth Rate Analysis (India)

A comprehensive data analysis project examining birth trends across Indian states (2010–2020) using MySQL, Python (Pandas, Matplotlib), and Jupyter Notebook.

## Project Highlights

- **Designed and structured** a relational database containing **50,000+ birth records** with an optimized schema (regions, states, districts, births) for efficient querying and analysis.
- **Applied advanced SQL techniques** including joins (3-table), CTEs, aggregations, and window functions (ranking, running totals, moving averages, YoY growth) to uncover demographic trends across 30 Indian states and 6 geographic regions.
- **Performed exploratory data analysis** using Pandas (summary statistics, pivot tables, enriched merges) and generated **8 visualizations** with Matplotlib to identify temporal and regional birth patterns.

## Schema Overview

```
regions  ──< states  ──< districts
                          │
                     births (fact table)
```

- **regions** — 6 geographic regions (North, South, East, West, Central, Northeast)
- **states** — 30 Indian states and union territories with population data
- **districts** — 98 districts across all states
- **births** — 51,744 birth records (state, district, year, month, gender, urban/rural, count)

## Technologies Used

| Component | Tools |
|-----------|-------|
| Database | MySQL (schema) / SQLite (in-notebook) |
| SQL | Joins, CTEs, Window Functions, Aggregations |
| Python | Pandas, NumPy, Matplotlib |
| Environment | Jupyter Notebook |

## Key Findings

1. **Declining trend** — Gradual decline in overall births from 2010–2020
2. **Regional concentration** — Central and East regions account for majority of births
3. **Gender imbalance** — Male births consistently outnumber female births (~51.5%)
4. **Seasonality** — September peaks (conception during winter holidays), February dips
5. **Urbanization** — Rural areas still dominate but urban share is growing
6. **Top states** — Uttar Pradesh, Maharashtra, Bihar have highest volumes

## SQL Techniques Demonstrated

- **Basic Aggregations** — `GROUP BY`, `SUM`, `AVG` with window percentages
- **Joins** — 3-table joins across births → states → regions
- **CTEs** — Year-over-year growth rate, above-average decline analysis
- **Window Functions** — `RANK()`, `DENSE_RANK()`, `SUM() OVER` (running total), `AVG() OVER` (moving average), `LAG()` (YoY comparison)

## Setup

```bash
pip install pandas numpy matplotlib
jupyter notebook BirthRateAnalysis.ipynb
```

## Files

| File | Description |
|------|-------------|
| `BirthRateAnalysis.ipynb` | Main analysis notebook |
| `sql_schema.sql` | MySQL database schema with indexes |
| `data_generation.py` | Script to generate synthetic Indian birth data |
| `births.csv` | 51,744 birth records |
| `states.csv` | 30 Indian states with region & population |
| `districts.csv` | 98 districts |
| `regions.csv` | 6 geographic regions |
