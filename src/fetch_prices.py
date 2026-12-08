import os
from datetime import date

import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("COINGECKO_API_KEY")

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {"vs_currency": "usd", "order": "market_cap_desc", "per_page": 100, "page": 1}
headers = {"x-cg-demo-api-key": key}

r = requests.get(url, params=params, headers=headers)
r.raise_for_status()

df = pd.DataFrame(r.json())
df["date"] = date.today().isoformat()

path = f"data/raw/prices_{date.today().isoformat()}.csv"
df.to_csv(path, index=False)
print(f"Saved {len(df)} rows to {path}")