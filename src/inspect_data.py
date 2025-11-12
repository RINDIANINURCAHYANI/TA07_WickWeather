# src/inspect_data.py
import pandas as pd
import sys
from pathlib import Path

path = Path("data/wick_weather.csv")  # ganti jika nama file beda

if not path.exists():
    print(f"File not found: {path.resolve()}")
    sys.exit(1)

try:
    df = pd.read_csv(path, nrows=10)
except Exception as e:
    print("Gagal baca file:", e)
    sys.exit(1)

print("=== Kolom file ===")
print(list(df.columns))
print("\n=== Contoh 10 baris ===")
print(df.head(10).to_string())
