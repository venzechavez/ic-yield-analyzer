from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SPECS = {
    "idd_ma": {"lsl": 3.50, "usl": 5.00, "unit": "mA", "label": "Supply Current (Idd)"},
    "vout_v": {"lsl": 3.267, "usl": 3.333, "unit": "V", "label": "Output Voltage (Vout)"},
    "vos_mv": {"lsl": -1.00, "usl": 1.00, "unit": "mV", "label": "Offset Voltage (Vos)"},
    "temp_c": {"lsl": 23.0, "usl": 27.0, "unit": "°C", "label": "Chuck Temp (Temp)"},
}

def compute_cpk(series: pd.Series, lsl: float, usl: float) -> float:
    mean = series.mean()
    std = series.std(ddof=1)
    if std == 0:
        return np.nan
    cpu = (usl - mean) / (3 * std)
    cpl = (mean - lsl) / (3 * std)
    return min(cpu, cpl)

def main():
    df = pd.read_csv("data/lot_001.csv")
    total_units = len(df)

    overall_pass = pd.Series(True, index=df.index)
    fail_counts = {}
    summary_rows = []

    for param, cfg in SPECS.items():
        lsl, usl = cfg["lsl"], cfg["usl"]
        values = df[param]

        passed = (values >= lsl) & (values <= usl)
        failed_qty = int((~passed).sum())
        fail_counts[cfg["label"]] = failed_qty

        overall_pass = overall_pass & passed

        raw_cpk = compute_cpk(values, lsl, usl)
        pass_cpk = compute_cpk(values[passed], lsl, usl)
        param_yield = (passed.sum() / total_units) * 100

        summary_rows.append({
        "Parameter": param,
        "Mean": round(values.mean(), 4),
        "Std": round(values.std(ddof=1), 4),
        "Fail_Count": failed_qty,
        "Param_Yield_%": round(param_yield, 2),
        "Raw_Cpk": round(raw_cpk, 2),
        "Pass_Cpk": round(pass_cpk, 2),
        })

    lot_passed = int(overall_pass.sum())
    lot_yield = (lot_passed / total_units) * 100

    summary_df = pd.DataFrame(summary_rows)
    print("=" * 72)
    print(f"LOT 001 SUMMARY | Tested: {total_units} | Passed: {lot_passed} | Yield: {lot_yield:.2f}%")
    print("=" * 72)
    print(summary_df.to_string(index=False))

    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    fig.suptitle(f"IC Lot 001 Parametric Yield Report (Overall Yield: {lot_yield:.2f}%)", fontsize=14, fontweight="bold")

    plot_axes = [axes[0, 0], axes[0, 1], axes[0, 2], axes[1, 0]]
    for ax, (param, cfg) in zip(plot_axes, SPECS.items()):
        values = df[param]
        lsl, usl = cfg["lsl"], cfg["usl"]
        raw_cpk = compute_cpk(values, lsl, usl)

        ax.hist(values, bins=40, color="#2b6cb0", edgecolor="white", alpha=0.85)
        ax.axvline(lsl, color="red", linestyle="--", linewidth=1.8, label=f"LSL ({lsl})")
        ax.axvline(usl, color="red", linestyle="--", linewidth=1.8, label=f"USL ({usl})")
        ax.set_title(f"{cfg['label']} | Raw Cpk: {raw_cpk:.2f}")
        ax.set_xlabel("Unit Count")
        ax.legend(fontsize=8)
        ax.grid(axis="y", alpha=0.3)

    pareto_ax = axes[1, 1]
    axes[1, 2].axis("off")
    sorted_fails = dict(sorted(fail_counts.items(), key=lambda x: x[1], reverse=True))
    labels = list(sorted_fails.keys())
    counts = list(sorted_fails.values())
    cum_pct = np.cumsum(counts) / max(sum(counts), 1) * 100

    pareto_ax.bar(labels, counts, color="#c53030",alpha=0.85)
    pareto_ax.set_title("Failure Mode Pareto")
    pareto_ax.set_ylabel("Failed Units", color="#c53030")
    pareto_ax.tick_params(axis="x", labelsize=8, rotation=15)

    ax2 = pareto_ax.twinx()
    ax2.plot(labels, cum_pct, color="#1a202c", marker="o", linewidth=2)
    ax2.set_ylabel("Cumulative %")
    ax2.set_ylim(0, 110)

    failed_df = df[~overall_pass].sort_values(by="idd_ma", ascending=False)

    plt.tight_layout()
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    dashboard_path = reports_dir / "lot_001_dashboard.png"
    failed_csv_path = reports_dir / "lot_001_failures.csv"
    failed_df.to_csv(failed_csv_path, index=False)
    plt.savefig(dashboard_path, dpi=150)
    print(f"\nSaved Dashboard to {dashboard_path}")
    print(f"\nSaved Failures CSV to {failed_csv_path}")
    plt.show()

if __name__ == "__main__":
    main()