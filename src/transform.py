"""Pandas transformation layer - clean & enrich retail data."""
from __future__ import annotations

import pandas as pd

from .data_loader import get_engine


def load_fact() -> pd.DataFrame:
    """Return the enriched transaction fact table with revenue, profit, and date parts."""
    engine = get_engine()
    txn = pd.read_sql("SELECT * FROM transactions", engine, parse_dates=["order_date"])
    prod = pd.read_sql("SELECT product_id, product_name, category, unit_price, unit_cost FROM products", engine)
    cust = pd.read_sql("SELECT customer_id, customer_name, city FROM customers", engine)

    df = txn.merge(prod, on="product_id", how="left").merge(cust, on="customer_id", how="left")
    df["gross_revenue"] = df["quantity"] * df["unit_price"]
    df["discount_amt"] = df["gross_revenue"] * (df["discount_pct"] / 100)
    df["net_revenue"] = df["gross_revenue"] - df["discount_amt"]
    df["cogs"] = df["quantity"] * df["unit_cost"]
    df["profit"] = df["net_revenue"] - df["cogs"]
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    df["quarter"] = df["order_date"].dt.to_period("Q").astype(str)
    df["day_of_week"] = df["order_date"].dt.day_name()
    return df


def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("month", as_index=False)["net_revenue"].sum()
              .sort_values("month"))


def top_products(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return (df.groupby(["product_id", "product_name"], as_index=False)
              .agg(revenue=("net_revenue", "sum"), units=("quantity", "sum"))
              .sort_values("revenue", ascending=False)
              .head(n))


def region_performance(df: pd.DataFrame) -> pd.DataFrame:
    return (df.groupby("region", as_index=False)
              .agg(revenue=("net_revenue", "sum"),
                   orders=("order_id", "nunique"),
                   profit=("profit", "sum"))
              .sort_values("revenue", ascending=False))


def yoy_growth(df: pd.DataFrame) -> pd.DataFrame:
    yearly = df.groupby("year", as_index=False)["net_revenue"].sum().sort_values("year")
    yearly["yoy_pct"] = yearly["net_revenue"].pct_change() * 100
    return yearly
