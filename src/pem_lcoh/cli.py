from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pem_lcoh.pem import city_lcoh, pem_cell_voltage


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    j = np.linspace(0.05, 2.8, 100)
    cities = [city_lcoh("Jodhpur", 0.31, 0.028), city_lcoh("Bhuj", 0.34, 0.030), city_lcoh("Chennai", 0.25, 0.036)]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(j, pem_cell_voltage(j, 333.15), lw=2, label="60 °C, 30 bar")
    axes[0].plot(j, pem_cell_voltage(j, 353.15), lw=2, label="80 °C, 30 bar")
    axes[0].set(xlabel="Current Density j (A/cm²)", ylabel="Cell Voltage V_cell (V)", title="PEM Electrolyzer Polarization Curve")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].bar([c["city"] for c in cities], [c["LCOH_USD_kg"] for c in cities], color=["#f59e0b", "#0f766e", "#2563eb"])
    axes[1].set(ylabel="LCOH (USD/kg H₂)", title="India 3-City Illustrative LCOH")
    axes[1].grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "E-01", "data_origin": "synthetic_solar_cf_and_electrochemistry", "cities": cities}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text("# E-01 Verification Report\n\n" + "\n".join(f"- **{c['city']}:** SEC={c['SEC_kWh_kg']:.1f} kWh/kg, LCOH=${c['LCOH_USD_kg']:.2f}/kg" for c in cities) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
