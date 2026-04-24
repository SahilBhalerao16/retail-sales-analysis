"""Interactive retail sales dashboard."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.transform import (
    load_fact,
    monthly_revenue,
    top_products,
    region_performance,
    yoy_growth,
)
from src.analysis import compute_kpis

st.set_page_config(page_title="Retail Sales Analytics", page_icon="🛒", layout="wide")


@st.cache_data(show_spinner="Loading data...")
def _load() -> pd.DataFrame:
    return load_fact()


st.title("🛒 Retail Sales Analytics Dashboard")
st.caption("Interactive analysis of retail transactions — revenue, products, regions, and growth.")

try:
    df = _load()
except Exception as e:
    st.error(f"Couldn't load data. Did you run `python data/generate_data.py` and `python -m src.data_loader`? ({e})")
    st.stop()

# Sidebar filters
st.sidebar.header("Filters")
min_d, max_d = df["order_date"].min().date(), df["order_date"].max().date()
date_range = st.sidebar.date_input("Order date range", (min_d, max_d), min_value=min_d, max_value=max_d)
regions = st.sidebar.multiselect("Region", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
cats = st.sidebar.multiselect("Category", sorted(df["category"].unique()), default=sorted(df["category"].unique()))

mask = (
    df["order_date"].dt.date.between(date_range[0], date_range[1])
    & df["region"].isin(regions)
    & df["category"].isin(cats)
)
fdf = df.loc[mask]

if fdf.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# KPI cards
kpi = compute_kpis(fdf)
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Revenue", f"₹{kpi.total_revenue:,.0f}")
c2.metric("Orders", f"{kpi.total_orders:,}")
c3.metric("Customers", f"{kpi.unique_customers:,}")
c4.metric("Avg Order Value", f"₹{kpi.avg_order_value:,.0f}")
c5.metric("Profit Margin", f"{kpi.profit_margin_pct:.1f}%")

st.divider()

# Monthly trend
col_a, col_b = st.columns(2)
with col_a:
    st.subheader("Monthly Revenue Trend")
    mr = monthly_revenue(fdf)
    fig = px.line(mr, x="month", y="net_revenue", markers=True)
    fig.update_layout(height=380, xaxis_title="Month", yaxis_title="Revenue (₹)")
    st.plotly_chart(fig, use_container_width=True)

with col_b:
    st.subheader("Region Performance")
    rp = region_performance(fdf)
    fig = px.bar(rp, x="region", y="revenue", color="region", text_auto=".2s")
    fig.update_layout(height=380, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# Top products
st.subheader("Top 10 Products by Revenue")
tp = top_products(fdf, n=10)
fig = px.bar(tp, x="revenue", y="product_name", orientation="h", text_auto=".2s")
fig.update_layout(height=420, yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig, use_container_width=True)

# YoY
st.subheader("Year-over-Year Growth")
y = yoy_growth(fdf)
st.dataframe(y.style.format({"net_revenue": "₹{:,.0f}", "yoy_pct": "{:+.2f}%"}), use_container_width=True)

# Raw sample
with st.expander("Sample raw rows"):
    st.dataframe(fdf.head(100), use_container_width=True)

st.caption("Built by Sahil Bhalerao · Python · Pandas · SQLite · Streamlit · Plotly")
