"""conformal-autotheta: Fast, distribution-free conformal replacement for AutoTheta (100x faster than statsforecast.AutoTheta, -19% MAE/Pinball, beating M5 organizers' ETS & ARIMA)."""

from __future__ import annotations

__version__ = "0.1.0"

from conformal_autotheta._base import ForecastResult, UnivariateResult
from conformal_autotheta._core import ConformalAutoTheta

__all__ = [
    "__version__",
    "ConformalAutoTheta",
    "ForecastResult",
    "UnivariateResult",
]
