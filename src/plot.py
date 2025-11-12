# src/plot.py
import pandas as pd
import matplotlib
# use Agg for headless server (Railway)
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
from pathlib import Path

IN_CSV = Path("output/sim_results.csv")
OUT_FIG = Path("reports/figure_simulation.png")

def plot_results():
    if not IN_CSV.exists():
        raise FileNotFoundError(f"Sim results not found: {IN_CSV}. Jalankan simulate.py dulu.")
    df = pd.read_csv(IN_CSV, parse_dates=['Datetime'])
    t = df['Datetime']
    Tamb = df['Tamb']
    T_sim = df['T_sim']
    u = df['u']

    plt.figure(figsize=(10,6))

    ax1 = plt.subplot(2,1,1)
    ax1.plot(t, Tamb, label='Tamb (data)', linewidth=1)
    ax1.plot(t, T_sim, label='T_sim (model)', linewidth=2)
    ax1.set_ylabel('Suhu (°C)')
    ax1.legend()
    ax1.grid(True)

    ax2 = plt.subplot(2,1,2, sharex=ax1)
    ax2.step(t, u, where='post', linestyle='--')
    ax2.set_ylabel('Kontrol u(t)')
    ax2.set_xlabel('Waktu')
    ax2.grid(True)

    plt.tight_layout()
    os.makedirs(OUT_FIG.parent, exist_ok=True)
    plt.savefig(OUT_FIG, dpi=150)
    plt.close()
    print(f"Saved figure to {OUT_FIG}")

if __name__ == "__main__":
    plot_results()
