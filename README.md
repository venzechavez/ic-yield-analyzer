# IC Parametric Yield & Capability Analyzer

* **Synthetic Lot Generation & Screening:** Simulates realistic semiconductor parametric test data ($I_{DD}$, $V_{OUT}$, and $V_{OS}$) with injected defect outliers in `data/lot_001.csv` and screens each Device Under Test (DUT) against lower and upper specification limits (`LSL`/`USL`).
* **Parameter & Overall Lot Yield (%):** Computes individual pass rates for each electrical test alongside the combined lot yield percentage across all parameters.
* **Raw vs. Passing $C_{pk}$ Comparison:** Evaluates Process Capability Index ($C_{pk}$) across the full population (`Raw_Cpk`) versus the screened passing population (`Pass_Cpk`) to separate outlier failures from baseline process capability.
* **Failure Pareto & Dashboard Reporting:** Generates a 2×3 visualization dashboard (`reports/lot_001_dashboard.png`) featuring parameter histograms with spec limits and a sorted Failure Mode Pareto chart with cumulative defect percentage, plus an exported CSV of failing chips (`reports/lot_001_failures.csv`) ranked from highest $I_{DD}$ to lowest.
* **How to Run:** Install dependencies (`pip install numpy pandas matplotlib`), run the generator script first to populate `data/lot_001.csv`, and then execute your analysis script (`python analyze_lot.py`) from the root folder to print the summary report and generate all outputs.

![Lot 001 Dashboard](reports/lot_001_dashboard.png)