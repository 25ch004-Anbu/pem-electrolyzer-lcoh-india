# `E-01` — Dynamic PEM Electrolyzer Polarization, Degradation & Solar-PV Coupling Model (India LCOH)

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Renewable Energy & Fuels | **Tier:** Advanced | **Priority Score:** 9.04/10 (Rank #2)  
> **Contribution Class:** `Integration + India Mission Context` | **Data Provenance:** `synthetic_solar_cf_and_electrochemistry`

## Engineering Problem
India's National Green Hydrogen Mission targets 5 MMT/year by 2030, yet grid-connected vs. off-grid solar-wind PEM electrolysis suffers nonlinear part-load efficiency drops, thermal transients, stack degradation, and high Levelized Cost of Hydrogen (₹/kg LCOH).

## Scope & Implementation Summary
Dynamic PEM water electrolyzer polarization curve (Nernst + Butler-Volmer activation + Nafion ohmic + mass-transport losses) coupled with stylized India 3-city solar profiles (Jodhpur, Bhuj, Chennai) for Levelized Cost of Hydrogen (LCOH).

## Mathematical Model & Governing Equations
- Cell voltage: $V_{cell}(j) = E_{rev}(T,P) + \eta_{act}(j) + j R_{ohm}(T) + \eta_{conc}(j)$
- Hydrogen rate: $\dot{n}_{H_2} = \eta_F \frac{I}{2F}$
- LCOH: $\mathrm{LCOH} = \frac{\mathrm{CRF}\cdot CAPEX + OPEX + C_{elec}}{M_{H_2,yr}}$ (USD/kg H₂)

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/pem-electrolyzer-lcoh-india.git
cd pem-electrolyzer-lcoh-india
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m pem_lcoh.cli --out-dir results
```

## Repository Layout
```text
pem-electrolyzer-lcoh-india/
├── src/pem_lcoh/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Carmo, M., Fritz, D. L., Mergel, J., & Stolten, D. (2013). *Int. J. Hydrogen Energy*, 38(12), 4901-4934.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/pem-electrolyzer-lcoh-india`.
