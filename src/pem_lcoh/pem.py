"""PEM cell polarization curve and annualized India 3-city LCOH."""
from __future__ import annotations

import numpy as np

R_GAS = 8.314462618
FARADAY = 96485.33212


def pem_cell_voltage(j_a_cm2: np.ndarray, temp_k: float = 343.15, p_bar: float = 30.0) -> np.ndarray:
    e_rev = 1.229 - 0.00085 * (temp_k - 298.15) + (R_GAS * temp_k / (2.0 * FARADAY)) * np.log(p_bar)
    j = np.maximum(j_a_cm2, 1e-4)
    j0 = 1e-3 * np.exp(-3000.0 * (1.0 / temp_k - 1.0 / 343.15))
    eta_act = (R_GAS * temp_k / (0.5 * 2.0 * FARADAY)) * np.arcsinh(j / (2.0 * j0))
    r_ohm = 0.14 * np.exp(1200.0 * (1.0 / temp_k - 1.0 / 343.15))  # ohm*cm^2
    eta_conc = 0.04 * np.power(np.clip(j / 3.2, 0.0, 0.99), 2)
    return e_rev + eta_act + j * r_ohm + eta_conc


def city_lcoh(city: str, capacity_factor: float, elec_usd_kwh: float = 0.032, capex_usd_kw: float = 1100.0) -> dict[str, object]:
    j_op = 1.8
    v_op = float(pem_cell_voltage(np.array([j_op]))[0])
    sec_kwh_kg = (v_op * 2.0 * FARADAY / 2.016e-3) / (3.6e6 * 0.97)  # Faraday eff 97%
    crf = 0.08 * (1.08**20) / (1.08**20 - 1.0)
    h2_kg_per_kw_yr = (8760.0 * capacity_factor) / sec_kwh_kg
    lcoh_cap = crf * capex_usd_kw / h2_kg_per_kw_yr
    lcoh_om = 0.03 * capex_usd_kw / h2_kg_per_kw_yr
    lcoh_el = elec_usd_kwh * sec_kwh_kg
    return {"city": city, "CF": capacity_factor, "V_cell_V": v_op, "SEC_kWh_kg": float(sec_kwh_kg), "LCOH_USD_kg": float(lcoh_cap + lcoh_om + lcoh_el)}
