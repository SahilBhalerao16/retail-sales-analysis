"""Load CSVs into a local SQLite database."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DB_PATH = ROOT / "data" / "retail.db"


def get_engine():
    return create_engine(f"sqlite:///{DB_PATH}")


def load_all() -> None:
    engine = get_engine()
    for name in ("customers", "products", "transactions"):
        csv = RAW / f"{name}.csv"
        if not csv.exists():
            raise FileNotFoundError(f"{csv} missing. Run data/generate_data.py first.")
        df = pd.read_csv(csv)
        df.to_sql(name, engine, if_exists="replace", index=False)
        print(f"Loaded {len(df):,} rows into '{name}'")
    print(f"DB ready at {DB_PATH}")


if __name__ == "__main__":
    load_all()
