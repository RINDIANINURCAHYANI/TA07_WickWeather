import os
import sys
import pandas as pd
import numpy as np

# Tambahkan src ke path (agar import model.py lancar)
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from model import FirstOrderThermal  # model.py ada di src/

# Paths
PREP_PATH = os.path.join(ROOT_DIR, "..", "output", "preprocessed.csv")
OUT_CSV = os.path.join(ROOT_DIR, "..", "output", "sim_results.csv")

# ================= Control signal =================
def make_control_signal(index, mode="step"):
    n = len(index)
    t_seconds = (index - index[0]).total_seconds()
    t_hours = t_seconds / 3600.0

    if mode == "zero":
        return np.zeros(n)
    elif mode == "step":
        return np.where(t_hours >= 2.0, 1.0, 0.0)
    elif mode == "ramp":
        return np.clip(t_hours / 6.0, 0, 1)
    elif mode == "sine":
        return 0.5 * (1 + np.sin(2 * np.pi * t_hours / 24.0))
    else:
        return np.zeros(n)

# ================= Simulate =================
def simulate(tau=3600.0, beta=0.05, control_mode="step"):
    # Load preprocessed data
    if not os.path.exists(PREP_PATH):
        raise FileNotFoundError(f"File preprocess tidak ditemukan: {PREP_PATH}")

    df = pd.read_csv(PREP_PATH, parse_dates=["date"])
    df = df.set_index("date")
    Tamb = df["Tamb"].to_numpy()
    index = df.index
    dt_seconds = (index[1] - index[0]).total_seconds()
    n = len(index)

    # Buat model
    model = FirstOrderThermal(tau=tau, beta=beta)
    u = make_control_signal(index, mode=control_mode)

    # Simulasi RK4
    T = np.zeros(n)
    T[0] = Tamb[0]

    for i in range(1, n):
        T[i] = model.step_rk4(T[i-1], Tamb[i-1], u[i-1], dt_seconds)

    # Save results
    out = pd.DataFrame({
        "Datetime": index,
        "Tamb": Tamb,
        "u": u,
        "T_sim": T
    })
    os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    out.to_csv(OUT_CSV, index=False)
    print(f"✅ Simulation saved to {OUT_CSV}")
    return out


if __name__ == "__main__":
    simulate(tau=3600.0, beta=0.08, control_mode="step")
