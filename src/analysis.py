"""High-level KPIs for the retail dashboard."""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass
class KPIs:
    total_revenue: float
    total_orders: int
    unique_customers: int
    avg_order_value: float
    total_profit: float
    profit_margin_pct: float


def compute_kpis(df: pd.DataFrame) -> KPIs:
    total_rev = float(df["net_revenue"].sum())
    total_profit = float(df["profit"].sum())
    orders = int(df["order_id"].nunique())
    return KPIs(
        total_revenue=total_rev,
        total_orders=orders,
        unique_customers=int(df["customer_id"].nunique()),
        avg_order_value=total_rev / orders if orders else 0.0,
        total_profit=total_profit,
        profit_margin_pct=(total_profit / total_rev * 100) if total_rev else 0.0,
    )
