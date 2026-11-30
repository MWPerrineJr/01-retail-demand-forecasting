"""Tests for the seasonal-naive baseline."""

import pandas as pd
import pytest

from src.baseline import seasonal_naive_forecast


def make_history(days: int = 14) -> pd.DataFrame:
    """Two series whose sales equal the day index (store 2 offset by 100)."""
    dates = pd.date_range("2017-01-01", periods=days, freq="D")
    frames = [
        pd.DataFrame(
            {
                "store_nbr": store,
                "family": "GROCERY I",
                "date": dates,
                "sales": [float(day + 100 * (store - 1)) for day in range(days)],
            }
        )
        for store in (1, 2)
    ]
    return pd.concat(frames, ignore_index=True)


def test_repeats_last_week_for_each_series() -> None:
    forecast = seasonal_naive_forecast(make_history(), horizon=14)

    last_week = [7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0]
    assert forecast.query("store_nbr == 1")["forecast"].tolist() == last_week * 2
    assert forecast.query("store_nbr == 2")["forecast"].tolist() == [
        value + 100 for value in last_week * 2
    ]


def test_forecast_dates_follow_history() -> None:
    forecast = seasonal_naive_forecast(make_history(), horizon=14)

    assert forecast["date"].min() == pd.Timestamp("2017-01-15")
    assert forecast["date"].max() == pd.Timestamp("2017-01-28")


def test_missing_recent_sales_raises() -> None:
    history = make_history()
    history = history.drop(history.index[-1])

    with pytest.raises(ValueError, match="last 7 days"):
        seasonal_naive_forecast(history)
