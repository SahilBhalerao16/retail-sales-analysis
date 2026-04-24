# Retail Sales Data Analysis

End-to-end retail analytics project: synthetic transaction data → SQL warehouse
→ Pandas transformations → interactive Streamlit dashboard + Power BI spec.

## Problem
Retailers need to understand *what sells where, when, and to whom*. This project
simulates 50k transactions across 3 years and answers:

- How is revenue trending month-over-month and year-over-year?
- Which products and categories drive the top line?
- Which regions are over/under-performing on profit?
- Who are the most valuable customers?

## Tech stack
**Python** · **Pandas** · **SQL (SQLite)** · **Streamlit** · **Plotly** ·
**Jupyter** · **Power BI** (DAX / Power Query spec in [`powerbi/`](powerbi/))

## Project structure
```
retail-sales-analysis/
├── data/generate_data.py     # synthetic data generator (Faker + NumPy)
├── src/                      # data_loader, transform, analysis
├── sql/queries.sql           # 6 production-style SQL queries (joins, window fns, CTEs)
├── notebooks/eda.ipynb       # exploratory data analysis
├── app/streamlit_app.py      # interactive dashboard
└── powerbi/                  # Power BI rebuild guide + .pbix placeholder
```

## How to run
```bash
# from repo root, with the shared venv activated
pip install -r requirements.txt
python data/generate_data.py         # generates 3 CSVs in data/raw/
python -m src.data_loader            # loads them into data/retail.db
streamlit run app/streamlit_app.py   # opens interactive dashboard
```

## Dashboard features
- Date range, region, and category filters
- 5 KPI cards: Revenue, Orders, Customers, AOV, Profit Margin
- Monthly revenue trendline
- Region performance bar chart
- Top-10 products horizontal bar
- Year-over-year growth table

## Screenshots
_Add after running — `streamlit run app/streamlit_app.py` then capture the main page._

## Author
**Sahil Bhalerao** — [LinkedIn](https://www.linkedin.com/in/sahil-bhalerao-0052151b8/) · sahilbhalerao1622003@gmail.com

## License
MIT
