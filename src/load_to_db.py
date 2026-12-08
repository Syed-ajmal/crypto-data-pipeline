import os
from datetime import date

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

today = date.today().isoformat()
df = pd.read_csv(f"data/raw/prices_{today}.csv")
df = df[["date", "id", "symbol", "name", "current_price", "market_cap",
         "total_volume", "price_change_percentage_24h"]]
df["date"] = pd.to_datetime(df["date"]).dt.date

with engine.begin() as conn:
    conn.execute(text(
        "CREATE TABLE IF NOT EXISTS prices ("
        "date DATE, id TEXT, symbol TEXT, name TEXT, current_price DOUBLE PRECISION, "
        "market_cap DOUBLE PRECISION, total_volume DOUBLE PRECISION, "
        "price_change_percentage_24h DOUBLE PRECISION)"
    ))
    conn.execute(text("DELETE FROM prices WHERE date = :d"), {"d": today})
    df.to_sql("prices", conn, if_exists="append", index=False)

print(f"Loaded {len(df)} rows for {today}")