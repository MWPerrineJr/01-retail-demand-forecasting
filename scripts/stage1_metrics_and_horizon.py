"""Stage 1.2 - add horizon, granularity and success metrics to the framing doc."""

from pathlib import Path
from textwrap import dedent

DOC_PATH = Path("docs/problem_framing.md")
MARKER = "## 1.2 Horizon, granularity and success metrics"

SECTION = dedent("""\

    ## 1.2 Horizon, granularity and success metrics

    ### Forecast setup
    - **Horizon:** 28 days ahead (four weekly ordering cycles)
    - **Granularity:** store x product family x day
    - **Refresh:** weekly, every Monday, using data through Sunday
    - **Output:** point forecast + 80% prediction interval

    ### Metrics
    - **Primary: WAPE** = sum(|actual - forecast|) / sum(actual)
      Volume-weighted, handles zero-sales days, reads as "% of units missed".
    - **Secondary: MASE** = model MAE / seasonal-naive MAE (lag 7)
      Below 1.0 means we beat the baseline; comparable across series.
    - **Bias** = sum(forecast - actual) / sum(actual)
      Positive = over-forecasting (spoilage), negative = under (stockouts).
    - **Interval coverage:** share of actuals inside the 80% interval
      (target 75-85%).
    - **Not used: MAPE** (undefined when actual = 0; small series dominate).

    ### Targets (confirmed once the baseline is scored)
    - WAPE at least 15% lower than the seasonal-naive baseline
    - MASE below 1.0 for at least 80% of store-family series
    - Absolute bias within 3%
    """)

TICKS = (
    "- [ ] Horizon and refresh cadence confirmed",
    "- [ ] Success metric and target improvement over baseline",
)


def append_section(path: Path, marker: str, section: str) -> None:
    """Append a section once and tick the open questions it resolves."""
    text = path.read_text(encoding="utf-8")
    if marker in text:
        raise ValueError(f"{marker!r} is already in {path}; edit the file instead.")
    for line in TICKS:
        text = text.replace(line, line.replace("[ ]", "[x]", 1))
    path.write_text(text.rstrip("\n") + "\n" + section, encoding="utf-8")
    print(f"Updated {path}")


if __name__ == "__main__":
    append_section(DOC_PATH, MARKER, SECTION)
