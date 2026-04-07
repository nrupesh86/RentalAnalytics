import pandas as pd
import streamlit as st


def _format_inr(value: float | None) -> str:
    if value is None or pd.isna(value):
        return ""
    return f"₹{value:,.0f}"


def _format_increment(value: float) -> str:
    return f"{value:.1f}%" if value % 1 else f"{int(value)}%"


def render_rental_comparison_table(projection_df: pd.DataFrame, scenarios: list[dict]) -> None:
    if projection_df.empty:
        st.info("No projection data available for table.")
        return

    month_series = pd.Series(sorted(projection_df["month"].unique()))
    table_df = pd.DataFrame({"month": month_series})

    for scenario in scenarios:
        scenario_name = scenario["scenario"]
        increment_pct = scenario["annual_increment_pct"]

        scenario_df = projection_df[projection_df["scenario"] == scenario_name][
            ["month", "net_rental", "accumulated_net_rental"]
        ].copy()

        net_col_key = f"{scenario_name}_net"
        accum_col_key = f"{scenario_name}_accum"
        scenario_df = scenario_df.rename(
            columns={
                "net_rental": net_col_key,
                "accumulated_net_rental": accum_col_key,
            }
        )

        table_df = table_df.merge(scenario_df, on="month", how="left")

        net_header = f"{scenario_name} - Net Unit Rental Increment: {_format_increment(increment_pct)}"
        accum_header = f"{scenario_name} - Accumulated Rental - Increment: {_format_increment(increment_pct)}"

        table_df[net_header] = table_df[net_col_key].apply(_format_inr)
        table_df[accum_header] = table_df[accum_col_key].apply(_format_inr)
        table_df = table_df.drop(columns=[net_col_key, accum_col_key])

    table_df["Month"] = pd.to_datetime(table_df["month"]).dt.strftime("%B %Y")
    ordered_columns = ["Month"] + [column for column in table_df.columns if column not in {"month", "Month"}]
    table_df = table_df[ordered_columns]

    st.subheader("Monthly Rental Comparison Table")
    st.markdown(
        """
        <style>
        .rental-table-wrap {
            width: 100%;
            overflow-x: auto;
        }
        .rental-table-wrap table {
            min-width: 1100px;
            border-collapse: collapse;
        }
        .rental-table-wrap thead th {
            position: sticky;
            top: 0;
            z-index: 2;
            background: rgba(16, 19, 33, 0.98);
            vertical-align: bottom;
            padding: 0.6rem 0.5rem;
        }
        .rental-table-wrap td {
            white-space: nowrap;
            padding: 0.4rem 0.5rem;
        }
        .rental-table-wrap th:first-child,
        .rental-table-wrap td:first-child {
            position: sticky;
            left: 0;
            z-index: 1;
            background: rgba(16, 19, 33, 0.98);
        }
        .rental-table-wrap thead th:first-child {
            z-index: 3;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    table_html = table_df.to_html(index=False, escape=False)
    st.markdown(f'<div class="rental-table-wrap">{table_html}</div>', unsafe_allow_html=True)
