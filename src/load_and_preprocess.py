import pandas as pd
import numpy as np
import os

DATA_PATH = "data/wick_weather.csv"
OUT_PATH = "output/preprocessed.csv"

def load_and_preprocess(path=DATA_PATH, save=True):
    """
    Load, bersihkan, dan simpan data cuaca Wick agar siap dipakai pipeline.
    Aman dari error parsing, string, dan format tanggal.
    """

    # 1️⃣ Baca CSV: lewati metadata awal (5 baris pertama)
    df = pd.read_csv(
        path,
        skiprows=5,
        sep=r"\s+",
        engine="python",
        on_bad_lines="skip"
    )

    # 2️⃣ Pastikan kolom utama ada
    if not {"yyyy", "mm", "tmax", "tmin"}.issubset(df.columns):
        raise ValueError(f"Kolom wajib tidak ditemukan. Kolom yang ada: {df.columns.tolist()}")

    # 3️⃣ Konversi kolom ke numeric dengan aman
    df["tmax"] = pd.to_numeric(df["tmax"], errors="coerce")
    df["tmin"] = pd.to_numeric(df["tmin"], errors="coerce")

    # Hapus baris yang tidak punya data suhu
    df = df.dropna(subset=["tmax", "tmin"])

    # 4️⃣ Gabungkan tahun dan bulan jadi kolom tanggal
    df["date"] = pd.to_datetime(df["yyyy"].astype(int).astype(str) + "-" + df["mm"].astype(int).astype(str) + "-01")

    # 5️⃣ Buat suhu rata-rata (Tamb)
    df["Tamb"] = (df["tmax"] + df["tmin"]) / 2.0

    # 6️⃣ Rapikan: simpan hanya kolom yang dibutuhkan
    df = df[["date", "Tamb"]].sort_values("date").reset_index(drop=True)

    # 7️⃣ Isi missing value dengan interpolasi
    df["Tamb"] = df["Tamb"].interpolate(method="linear")

    # 8️⃣ Simpan hasil
    if save:
        os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
        df.to_csv(OUT_PATH, index=False)
        print(f"✅ Data berhasil diproses dan disimpan ke {OUT_PATH}")

    # 9️⃣ Tampilkan ringkasan
    print(f"📅 Rentang waktu data: {df['date'].min().date()} → {df['date'].max().date()}")
    print(f"📈 Jumlah data valid: {len(df)} baris")

    return df


if __name__ == "__main__":
    df = load_and_preprocess()
    print(df.head())
