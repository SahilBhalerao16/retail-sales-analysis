"""Generate synthetic retail sales transactions."""
from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from faker import Faker

SEED = 42
N_TRANSACTIONS = 50_000
N_CUSTOMERS = 5_000
N_PRODUCTS = 200
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 31)

CATEGORIES = ["Electronics", "Apparel", "Home", "Beauty", "Grocery", "Sports", "Books", "Toys"]
REGIONS = ["North", "South", "East", "West", "Central"]
PAYMENT_METHODS = ["Card", "UPI", "Cash", "Wallet", "NetBanking"]

OUT_DIR = Path(__file__).parent / "raw"


def generate() -> None:
    random.seed(SEED)
    np.random.seed(SEED)
    fake = Faker()
    Faker.seed(SEED)

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Customers
    customers = pd.DataFrame({
        "customer_id": [f"C{str(i).zfill(5)}" for i in range(1, N_CUSTOMERS + 1)],
        "customer_name": [fake.name() for _ in range(N_CUSTOMERS)],
        "email": [fake.unique.email() for _ in range(N_CUSTOMERS)],
        "city": [fake.city() for _ in range(N_CUSTOMERS)],
        "signup_date": [fake.date_between(start_date="-3y", end_date="today") for _ in range(N_CUSTOMERS)],
    })

    # Products
    products = pd.DataFrame({
        "product_id": [f"P{str(i).zfill(4)}" for i in range(1, N_PRODUCTS + 1)],
        "product_name": [fake.unique.bothify(text="Product-####-??").title() for _ in range(N_PRODUCTS)],
        "category": np.random.choice(CATEGORIES, size=N_PRODUCTS),
        "unit_price": np.round(np.random.uniform(50, 5000, size=N_PRODUCTS), 2),
        "unit_cost": lambda df: df["unit_price"] * np.random.uniform(0.4, 0.8, size=N_PRODUCTS),
    })
    products["unit_cost"] = np.round(products["unit_price"] * np.random.uniform(0.4, 0.8, size=N_PRODUCTS), 2)

    # Transactions
    days = (END_DATE - START_DATE).days
    dates = [START_DATE + timedelta(days=int(d)) for d in np.random.randint(0, days, size=N_TRANSACTIONS)]

    txn = pd.DataFrame({
        "order_id": [f"O{str(i).zfill(7)}" for i in range(1, N_TRANSACTIONS + 1)],
        "order_date": dates,
        "customer_id": np.random.choice(customers["customer_id"], size=N_TRANSACTIONS),
        "product_id": np.random.choice(products["product_id"], size=N_TRANSACTIONS),
        "quantity": np.random.choice([1, 1, 1, 2, 2, 3, 4, 5], size=N_TRANSACTIONS),
        "region": np.random.choice(REGIONS, size=N_TRANSACTIONS),
        "payment_method": np.random.choice(PAYMENT_METHODS, size=N_TRANSACTIONS),
        "discount_pct": np.round(np.random.choice([0, 0, 0, 5, 10, 15, 20], size=N_TRANSACTIONS), 2),
    })

    customers.to_csv(OUT_DIR / "customers.csv", index=False)
    products.to_csv(OUT_DIR / "products.csv", index=False)
    txn.to_csv(OUT_DIR / "transactions.csv", index=False)

    print(f"Wrote {len(customers):,} customers -> {OUT_DIR/'customers.csv'}")
    print(f"Wrote {len(products):,} products  -> {OUT_DIR/'products.csv'}")
    print(f"Wrote {len(txn):,} transactions -> {OUT_DIR/'transactions.csv'}")


if __name__ == "__main__":
    generate()
