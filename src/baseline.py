"""Seasonal-naive baseline: each future day repeats the same weekday last week."""

import pandas as pd

KEYS = ["store_nbr", "family"]
SEASON_LENGTH = 7


def seasonal_naive_forecast(
    history: pd.DataFrame,
    horizon: int = 28,
    season_length: int = SEASON_LENGTH,
) -> pd.DataFrame:
    """Forecast every series by repeating its last observed season.

    `history` needs columns store_nbr, family, date and sales, one row per
    series per day. Returns store_nbr, family, date and forecast.
    """
    last_date = history["date"].max()
    steps = pd.Series(range(1, horizon + 1))
    lags = season_length * ((steps - 1) // season_length + 1)

    future = pd.DataFrame(
        {
            "date": last_date + pd.to_timedelta(steps, unit="D"),
            "source_date": last_date + pd.to_timedelta(steps - lags, unit="D"),
        }
    )
    lookup = history.rename(columns={"date": "source_date", "sales": "forecast"})

    forecast = (
        history[KEYS]
        .drop_duplicates()
        .merge(future, how="cross")
        .merge(
            lookup[[*KEYS, "source_date", "forecast"]],
            on=[*KEYS, "source_date"],
            how="left",
        )
        .drop(columns="source_date")
        .sort_values([*KEYS, "date"], ignore_index=True)
    )
    if forecast["forecast"].isna().any():
        raise ValueError(
            f"Every series needs sales for the last {season_length} days of history."
        )
    return forecast
