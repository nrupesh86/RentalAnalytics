import streamlit as st

from charts.t1ch1_rental_comparison import render_rental_comparison_chart
from charts.t1ch2_rental_comparison import render_rental_comparison_table
from services.rental_comparison_service import (
    ANNUAL_RENTAL_INCREMENT_OPTIONS,
    DEFAULT_RENTAL_START_MONTHS,
    DEFAULT_ANNUAL_RENTAL_INCREMENT,
    DEFAULT_GROSS_RENTALS,
    GROSS_RENTAL_OPTIONS,
    RENTAL_START_MONTH_OPTIONS,
    TDS_RATE,
    build_comparison_projection_dataframe,
    calculate_net_unit_rental,
    format_inr,
)


def render_tab() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            overflow-x: hidden;
        }
        section.main > div {
            overflow-x: hidden;
        }
        section.main > div .block-container {
            padding-left: 0.8rem;
            padding-right: 0.8rem;
        }
        div[data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap;
            gap: 0.35rem;
        }
        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
            min-width: 0;
            flex: 1 1 0%;
            width: 33.33%;
        }
        div[data-testid="stSelectbox"] {
            min-width: 0;
            width: 100%;
        }
        div[data-testid="stSelectbox"] label {
            overflow-wrap: anywhere;
            margin-bottom: 0.1rem;
        }
        div[data-testid="stSelectbox"] [data-baseweb="select"] {
            min-width: 0 !important;
            width: 100% !important;
        }
        div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
            min-width: 0 !important;
            padding-left: 0.35rem;
            padding-right: 0.25rem;
        }
        .comparison-text {
            font-size: 0.74rem;
            margin: 0.18rem 0;
            line-height: 1.2;
            overflow-wrap: anywhere;
        }
        .scenario-divider {
            display: none;
        }
        @media (max-width: 1024px) {
            div[data-testid="stSelectbox"] label {
                font-size: 0.76rem;
            }
            div[data-testid="stSelectbox"] [data-baseweb="select"] {
                font-size: 0.82rem;
            }
            .comparison-text {
                font-size: 0.68rem;
            }
            div[data-testid="stHorizontalBlock"] {
                gap: 0.25rem;
            }
        }
        @media (max-width: 768px) {
            section.main > div .block-container {
                padding-left: 0.35rem;
                padding-right: 0.35rem;
            }
            div[data-testid="stHorizontalBlock"] {
                flex-wrap: wrap;
                column-gap: 0.25rem;
                row-gap: 1.35rem;
            }
            div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
                width: 100%;
                flex: 1 1 100%;
                padding-bottom: 0.95rem;
            }
            div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
                min-height: 1.55rem;
                padding-top: 0;
                padding-bottom: 0;
            }
            .comparison-text {
                font-size: 0.6rem;
                margin: 0.12rem 0;
            }
            .scenario-divider {
                display: block;
                width: 100%;
                border-top: 4px dotted #ff0000 !important;
                margin: 1rem 0 0.15rem;
            }
        }
        @media (max-width: 480px) {
            div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
                min-height: 1.45rem;
            }
            .comparison-text {
                font-size: 0.54rem;
            }
            .scenario-divider {
                border-top-width: 3px !important;
                margin: 0.85rem 0 0.1rem;
            }
            div[data-testid="stHorizontalBlock"] {
                column-gap: 0.18rem;
                row-gap: 1.15rem;
            }
            div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
                padding-bottom: 0.8rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    comparison_cols = st.columns(3)
    selected_scenarios: list[dict] = []

    for idx, col in enumerate(comparison_cols):
        with col:
            unit_gross_rental = st.selectbox(
                f"Gross Unit Rental {idx + 1}",
                options=GROSS_RENTAL_OPTIONS,
                index=GROSS_RENTAL_OPTIONS.index(DEFAULT_GROSS_RENTALS[idx]),
                format_func=format_inr,
                key=f"gross_rental_{idx}",
            )

            net_unit_rental = calculate_net_unit_rental(unit_gross_rental, TDS_RATE)
            st.markdown('<p class="comparison-text">TDS: 10%</p>', unsafe_allow_html=True)
            st.markdown(
                f'<p class="comparison-text">Net Unit Rental: {format_inr(net_unit_rental)}</p>',
                unsafe_allow_html=True,
            )

            st.selectbox(
                f"Rental Start Month {idx + 1}",
                options=RENTAL_START_MONTH_OPTIONS,
                index=RENTAL_START_MONTH_OPTIONS.index(DEFAULT_RENTAL_START_MONTHS[idx]),
                key=f"rental_start_month_{idx}",
            )

            selected_start_month = st.session_state[f"rental_start_month_{idx}"]

            st.selectbox(
                f"Annual Rental Increment % {idx + 1}",
                options=ANNUAL_RENTAL_INCREMENT_OPTIONS,
                index=ANNUAL_RENTAL_INCREMENT_OPTIONS.index(DEFAULT_ANNUAL_RENTAL_INCREMENT),
                format_func=lambda value: f"{value:.1f}%" if value % 1 else f"{int(value)}%",
                key=f"annual_rental_increment_{idx}",
            )

            selected_annual_increment = st.session_state[f"annual_rental_increment_{idx}"]

            selected_scenarios.append(
                {
                    "scenario": f"Comparison {idx + 1}",
                    "gross_rental": unit_gross_rental,
                    "start_month": selected_start_month,
                    "annual_increment_pct": selected_annual_increment,
                }
            )

            if idx < len(comparison_cols) - 1:
                st.markdown('<div class="scenario-divider"></div>', unsafe_allow_html=True)

    st.markdown("---")
    projection_df = build_comparison_projection_dataframe(selected_scenarios)
    render_rental_comparison_chart(projection_df)
    st.markdown("---")
    render_rental_comparison_table(projection_df, selected_scenarios)
