import pandas as pd


TDS_RATE = 0.10
GROSS_RENTAL_OPTIONS = list(range(12000, 18001, 500))
DEFAULT_GROSS_RENTALS = [13500, 15000, 16000]
RENTAL_START_MONTH_OPTIONS = [
    "June 2026",
    "July 2026",
    "August 2026",
    "September 2026",
    "October 2026",
    "November 2026",
    "December 2026",
    "January 2027",
]
DEFAULT_RENTAL_START_MONTHS = ["June 2026", "September 2026", "January 2027"]
ANNUAL_RENTAL_INCREMENT_OPTIONS = [value / 10 for value in range(50, 101, 5)]
DEFAULT_ANNUAL_RENTAL_INCREMENT = 5.0
PROJECTION_END_MONTH = pd.Timestamp(year=2029, month=12, day=1)


def format_inr(value: float) -> str:
    return f"₹{value:,.0f}"


def calculate_tds(gross_rental: float, tds_rate: float = TDS_RATE) -> float:
    return gross_rental * tds_rate


def calculate_net_unit_rental(gross_rental: float, tds_rate: float = TDS_RATE) -> float:
    return gross_rental - calculate_tds(gross_rental, tds_rate)


def build_rental_projection_dataframe(
    scenario_name: str,
    gross_rental: float,
    start_month_label: str,
    annual_increment_pct: float,
) -> pd.DataFrame:
    start_month = pd.to_datetime(start_month_label, format="%B %Y")
    if start_month > PROJECTION_END_MONTH:
        return pd.DataFrame()

    month_series = pd.date_range(start=start_month, end=PROJECTION_END_MONTH, freq="MS")

    increment_factor = 1 + (annual_increment_pct / 100)
    records: list[dict] = []
    accumulated_net_rental = 0.0

    for month_index, month_value in enumerate(month_series):
        increment_cycles = month_index // 12
        current_gross_rental = gross_rental * (increment_factor**increment_cycles)
        current_net_rental = calculate_net_unit_rental(current_gross_rental)
        accumulated_net_rental += current_net_rental

        records.append(
            {
                "scenario": scenario_name,
                "month": month_value,
                "gross_rental": current_gross_rental,
                "net_rental": current_net_rental,
                "rental_increment_pct": annual_increment_pct,
                "accumulated_net_rental": accumulated_net_rental,
            }
        )

    return pd.DataFrame.from_records(records)


def build_comparison_projection_dataframe(scenarios: list[dict]) -> pd.DataFrame:
    frames = [
        build_rental_projection_dataframe(
            scenario_name=scenario["scenario"],
            gross_rental=scenario["gross_rental"],
            start_month_label=scenario["start_month"],
            annual_increment_pct=scenario["annual_increment_pct"],
        )
        for scenario in scenarios
    ]
    if not frames:
        return pd.DataFrame()

    return pd.concat(frames, ignore_index=True)
