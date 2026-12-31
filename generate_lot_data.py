from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=42)
n_units = 1000

unit_ids = [f"DUT_{i:04d}" for i in range(1, n_units + 1)]
idd_ma = rng.normal(loc=4.20, scale=0.15, size=n_units)
vout_v = rng.normal(loc=3.30, scale=0.008, size=n_units)
vos_mv = rng.normal(loc=0.05, scale=0.22, size=n_units)
temp_c = rng.normal(loc=25.0, scale=0.4, size=n_units)

idd_fail_idx = rng.choice(n_units, size=22, replace=False)
idd_ma[idd_fail_idx] += rng.uniform(1.2, 2.5, size=22)

vout_fail_idx = rng.choice(n_units, size=15, replace=False)
vout_v[vout_fail_idx] -= rng.uniform(0.06, 0.12, size=15)

vos_fail_idx = rng.choice(n_units, size=10, replace=False)
vos_mv[vos_fail_idx] += rng.uniform(1.1, 2.2, size=10)

temp_fail_idx = rng.choice(n_units, size=30, replace=False)
temp_c[temp_fail_idx] += rng.uniform(4.2, 6.7, size=30)

df = pd.DataFrame({
    "unit_id": unit_ids,
    "idd_ma": np.round(idd_ma, 4),
    "vout_v": np.round(vout_v, 5),
    "vos_mv": np.round(vos_mv, 4),
    "temp_c": np.round(temp_c, 3),
})

output_dir = Path("data")
output_dir.mkdir(exist_ok=True)
output_path = output_dir / "lot_001.csv"
df.to_csv(output_path, index=False)

print(f"Generated {len(df)} units at {output_path}")
print("\nQuick Summary Statistics:")
print(df.describe())