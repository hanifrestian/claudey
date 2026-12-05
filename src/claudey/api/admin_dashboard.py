"""Admin dashboard data: the monthly budget widget and the USD/IDR rate.

Both sources are optional. Spend needs a DeepSeek session token, and the
rate fetch falls back to a fixed value offline, so the dashboard always
renders.
"""

from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import httpx

from .deepseek_billing import billing_payload

RATE_URL = "https://open.er-api.com/v6/latest/USD"
RATE_TTL = timedelta(hours=6)
USD_IDR_FALLBACK = 18000.0  # seeded from a live fetch; used offline

#: Cached exchange rate; refreshed at most every RATE_TTL.
_rate_cache: dict[str, datetime | float | None] = {
    "rate": None,
    "fetched_at": None,
}


def usd_to_idr() -> float:
    """USD→IDR rate, cached for RATE_TTL, falling back when offline."""
    now = datetime.now(UTC)
    rate = _rate_cache["rate"]
    fetched_at = _rate_cache["fetched_at"]
    if (
        isinstance(rate, float)
        and isinstance(fetched_at, datetime)
        and now - fetched_at < RATE_TTL
    ):
        return rate
    try:
        with httpx.Client(timeout=3) as client:
            response = client.get(RATE_URL)
            response.raise_for_status()
            rate = float(response.json()["rates"]["IDR"])
    except Exception:
        rate = USD_IDR_FALLBACK
    _rate_cache["rate"] = rate
    _rate_cache["fetched_at"] = now
    return rate


def monthly_spend_usd(home: Path | None = None) -> float:
    """Sum DeepSeek billing cost for days in the current calendar month."""
    home = home or Path.home()
    month_prefix = datetime.now(UTC).strftime("%Y-%m")
    days = billing_payload(home)["days"]
    return round(
        sum(day["cost_usd"] for day in days if day["date"].startswith(month_prefix)),
        6,
    )


def dashboard_payload(
    monthly_budget_usd: float, home: Path | None = None
) -> dict[str, Any]:
    """Assemble what the sidebar budget and the Usage view render.

    A budget of 0 means none is set; the sidebar hides the widget then.
    """
    return {
        "usd_to_idr": usd_to_idr(),
        "monthly_spend_usd": monthly_spend_usd(home or Path.home()),
        "monthly_limit_usd": monthly_budget_usd,
    }
