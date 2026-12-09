# ConformalAutoTheta

**Fast, distribution-free conformal replacement for AutoTheta (100x faster than statsforecast.AutoTheta, -19% MAE/Pinball, beating M5 organizers' ETS & ARIMA).**

[![CI](https://github.com/valeman/ConformalAutoTheta/actions/workflows/tests.yml/badge.svg)](https://github.com/valeman/ConformalAutoTheta/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

Built as a pure-NumPy (+ optional Numba JIT) drop-in replacement for `statsforecast.AutoTheta` — zero `statsmodels`, `scipy`, or `R` dependencies, guaranteed **0% quantile crossing**, and also available inside the unified [pyconformal](https://github.com/valeman/pyconformal) library.

---

## Highlights

- **100× faster** than statsforecast AutoTheta (2.99 ms vs 299.84 ms per series) while cutting MAE by **−19.0%**, Pinball by **−19.4%**, and 90% Interval Score by **−25.5%** (**91.0%** vs 74.0% coverage!).
- **M5 Competition (All 42,840 Official Series, 2.2 min on 6 CPU cores):** achieves **0.1975 WSPL** (beating both official M5 ETS 0.2059 and ARIMA 0.2046; beating **21/50** Kaggle Top-50 winners on L10) and **0.6723 WRMSSE** (beating exogenous ESX 0.6791 and ARIMAX 0.6906 with zero exogenous features!).
- **Complete Fiorucci Dynamic Optimized Theta Engine:** spans STM/OTM/DSTM/DOTM, damped drift, additive/multiplicative/log decompositions, Recency-Center + GEB-Stabilized Tails, Conformal Hurdle intermittent guard, and optional exogenous regressors (`X`, `X_future`).

---

## Installation

```bash
pip install conformal-autotheta
# Optional Numba JIT acceleration (10x-100x faster):
pip install "conformal-autotheta[fast]"
```

## Quick Start

```python
import numpy as np
from conformal_autotheta import ConformalAutoTheta

rng = np.random.default_rng(0)
t = np.arange(180, dtype=float)
y = 100.0 + 0.25 * t + 12.0 * np.sin(2.0 * np.pi * t / 12.0) + rng.normal(0.0, 2.5, size=180)

# Multi-step point + distribution-free conformal intervals
model = ConformalAutoTheta(season_length=12).fit(y)
fc = model.forecast(h=12, level=(80, 95))
print(fc.predictions)  # shape (12,)
print(fc.intervals)    # shape (12, 2, 2) -> non-crossing 80% and 95% intervals

# Arbitrary multi-quantile grid (e.g., M5 9-quantile competition grid)
pt, Q = model.forecast_quantiles(h=12, quantiles=(0.05, 0.25, 0.5, 0.75, 0.95))

# Optional exogenous regressors (e.g., promotions, SNAP, holidays)
# model = ConformalAutoTheta(season_length=7, nonnegative=True).fit(y_train, X=X_train)
# fc_x = model.forecast(h=28, level=(80, 95), X_future=X_future)
```

---

## Verified Benchmarks

| Benchmark | Model | ms/ser | Point Error | Probabilistic | Coverage |
| --- | --- | :---: | :---: | :---: | :---: |
| 4-Regime Stress Suite (m=12, H=12) | **ConformalAutoTheta** | **2.99** | MAE **9.592** | Pinball **3.087** | **91.0%** *(target 90%)* |
| 4-Regime Stress Suite (m=12, H=12) | statsforecast AutoTheta | 299.84 | MAE 11.847 | Pinball 3.831 | 74.0% |
| M5 Official All 42,840 Series (m=7, H=28) | **ConformalAutoTheta** | **3.05** *(6-core wall)* | WRMSSE **0.6723** | WSPL **0.1975** | Upper q995 **99.1%** |
| M5 Official Organizers (Scores and Ranks) | ETS / ARIMA | — | WRMSSE 0.6710 (ES_bu) | WSPL 0.2059 / 0.2046 | Upper q995 97.2% |

---

## Conformal Methodology

ConformalAutoTheta replaces Gaussian parametric prediction intervals with **horizon-specific, signed (asymmetric), locally scaled sequential conformal quantiles**:

1. **Signed Per-Horizon Nonconformity Scores:** Computes analytical k-step-ahead rollouts at causal historical origins and takes separate lower/upper empirical quantiles at each lead time k = 1, ..., H — capturing skew, zero boundaries, and heavy tails natively without random-walk √k inflation.
2. **Recency-Center + GEB-Stabilized Tails:** Recency-weights center quantiles (ρ = 0.993) to adapt to volatility shifts while blending extreme tails (0.005, 0.025, 0.975, 0.995) with full-history unweighted quantiles via Guided Empirical Bayes (GEB) shrinkage so tail effective sample size never collapses.
3. **Causal Scale Floor & Intermittent Hurdle Guard:** Protects dense series from EWMA volatility underflow during zero-stretches and routes zero-inflated intermittent series to exact Conformal Hurdle quantiles.
4. **Causal Multi-Step Original-Scale CV Hedge:** Combines candidate specifications via exponentially weighted Hedge on causal multi-step pinball and RMSE holdout loss rather than single-model AICc selection.

---

## Paper & References

- **Research Paper:** [*ConformalAutoTheta: 100× Faster Distribution-Free Dynamic Optimized Theta Forecasting with GEB-Stabilized Conformal Tails*](project/paper/conformal_autotheta_paper.pdf) ([LaTeX source](project/paper/conformal_autotheta_paper.tex)).
- Valery Manokhin, B. Nurmatov, S. Sreenivas, and Y. Liang (2026). *Conformal Forecasting Benchmark Study*. Zenodo. [doi:10.5281/zenodo.24715782](https://doi.org/10.5281/zenodo.24715782)
- Also included in the unified Python conformal library: [valeman/pyconformal](https://github.com/valeman/pyconformal) and companion [valeman/conformal-ets](https://github.com/valeman/conformal-ets).

## License

MIT License — see [LICENSE](LICENSE).
