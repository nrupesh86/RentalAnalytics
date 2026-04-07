import streamlit as st


def _format_inr(value: int) -> str:
    return f"₹{value:,.0f}"


def _build_options(default_value: int, step: int) -> list[int]:
    upper_bound = max(default_value + (step * 10), 300000)
    return list(range(0, upper_bound + step, step))


def render_tab() -> None:
    # st.subheader("Estimated Monthly Cost Overheads (Entire Building - Completely borne by vendor)")

    # header_left, header_right = st.columns([1.8, 1.2])
    # header_left.markdown("**Expense Item**")
    # header_right.markdown("**Estimated Monthly Cost**")

    # expense_rows = [
    #     {"label": "Electricity", "default": 120000, "step": 10000},
    #     {"label": "Water & Sewage", "default": 40000, "step": 5000},
    #     {"label": "Staff (Manager + Reception + Housekeeping)", "default": 200000, "step": 10000},
    #     {
    #         "label": "Maintenance/Technicians (Electricity, Lifts, Water/Plumbing)",
    #         "default": 50000,
    #         "step": 5000,
    #     },
    #     {"label": "Marketing", "default": 100000, "step": 10000},
    # ]

    # total_estimated_cost = 0

    # for idx, row in enumerate(expense_rows):
    #     left_col, right_col = st.columns([1.8, 1.2])

    #     with left_col:
    #         st.markdown(row["label"])

    #     with right_col:
    #         options = _build_options(row["default"], row["step"])
    #         selected_cost = st.selectbox(
    #             f"Estimated Cost {idx + 1}",
    #             options=options,
    #             index=options.index(row["default"]),
    #             format_func=_format_inr,
    #             key=f"revenue_sharing_maintenance_cost_{idx}",
    #             label_visibility="collapsed",
    #         )
    #         total_estimated_cost += selected_cost

    # total_left_col, total_right_col = st.columns([1.8, 1.2])
    # total_left_col.markdown(
    #     '<span style="color:#ff0000; font-weight:700;">Total Estimated Monthly Cost</span>',
    #     unsafe_allow_html=True,
    # )
    # total_right_col.markdown(
    #     f'<span style="color:#ff0000; font-weight:700;">{_format_inr(total_estimated_cost)}</span>',
    #     unsafe_allow_html=True,
    # )

    # st.markdown("---")
    st.subheader("Revenue Estimates")

    revenue_left_col, revenue_right_col = st.columns([1.8, 1.2])
    revenue_left_col.markdown("Estimated daily revenue per unit (after taxes, platform commissions etc.,)")

    revenue_options = list(range(1500, 4001, 100))
    estimated_revenue_per_unit = revenue_right_col.selectbox(
        "Estimated revenue per unit",
        options=revenue_options,
        index=revenue_options.index(2000),
        format_func=_format_inr,
        key="revenue_sharing_estimated_revenue_per_unit",
        label_visibility="collapsed",
    )

    units_left_col, units_right_col = st.columns([1.8, 1.2])
    units_left_col.markdown("No. of units")
    number_of_units = units_right_col.selectbox(
        "No. of units",
        options=[40],
        index=0,
        key="revenue_sharing_number_of_units",
        label_visibility="collapsed",
    )

    occupancy_left_col, occupancy_right_col = st.columns([1.8, 1.2])
    occupancy_left_col.markdown(
        'Occupancy Rate<br><span style="font-size:0.8em;">(industry level occupancy rate is around 40% - 50%)</span>',
        unsafe_allow_html=True,
    )
    occupancy_options = list(range(0, 101, 5))
    occupancy_rate = occupancy_right_col.selectbox(
        "Occupancy Rate",
        options=occupancy_options,
        index=occupancy_options.index(40),
        format_func=lambda value: f"{value}%",
        key="revenue_sharing_occupancy_rate",
        label_visibility="collapsed",
    )

    monthly_revenue_estimate = estimated_revenue_per_unit * number_of_units * 30 * (occupancy_rate / 100)
    monthly_revenue_left_col, monthly_revenue_right_col = st.columns([1.8, 1.2])
    monthly_revenue_left_col.markdown(
        '<span style="color:#ff0000; font-weight:700;">Monthly (30 days) Revenue Estimate</span>',
        unsafe_allow_html=True,
    )
    monthly_revenue_right_col.markdown(
        f'<span style="color:#ff0000; font-weight:700;">{_format_inr(int(monthly_revenue_estimate))}</span>',
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.subheader("Revenue Sharing & Owner Revenue Estimates")

    sharing_left_col, sharing_right_col = st.columns([1.8, 1.2])
    sharing_left_col.markdown(
        'Revenue sharing percentage of owner<br><span style="font-size:0.8em;">(there could be many revenue sharing models, but here I assume a model with 0 cost sharing, a minimum guaranteed rental revenue, and some revenue sharing)</span>',
        unsafe_allow_html=True,
    )

    sharing_options = list(range(10, 101, 5))
    owner_sharing_percentage = sharing_right_col.selectbox(
        "Revenue sharing percentage of owner",
        options=sharing_options,
        index=sharing_options.index(20),
        format_func=lambda value: f"{value}%",
        key="revenue_sharing_owner_percentage",
        label_visibility="collapsed",
    )

    minimum_gross_left_col, minimum_gross_right_col = st.columns([1.8, 1.2])
    minimum_gross_left_col.markdown("Minimum Monthly Gross Unit Rental")
    minimum_gross_options = list(range(5000, 15001, 1000))
    minimum_monthly_gross_unit_rental = minimum_gross_right_col.selectbox(
        "Minimum Monthly Gross Unit Rental",
        options=minimum_gross_options,
        index=minimum_gross_options.index(8000),
        format_func=_format_inr,
        key="revenue_sharing_minimum_monthly_gross_unit_rental",
        label_visibility="collapsed",
    )

    monthly_owner_share_left_col, monthly_owner_share_right_col = st.columns([1.8, 1.2])
    monthly_owner_share_left_col.markdown(
        f"Monthly owner revenue share (full building - as per owner revenue sharing of {owner_sharing_percentage}%)"
    )
    monthly_owner_revenue_share = monthly_revenue_estimate * (owner_sharing_percentage / 100)
    monthly_owner_share_right_col.markdown(_format_inr(int(monthly_owner_revenue_share)))

    monthly_owner_unit_left_col, monthly_owner_unit_right_col = st.columns([1.8, 1.2])
    monthly_owner_unit_left_col.markdown(
        "Monthly owner revenue share (per unit - as per owner revenue sharing of 20%)"
    )
    monthly_owner_revenue_share_per_unit = monthly_owner_revenue_share / number_of_units
    monthly_owner_unit_right_col.markdown(_format_inr(int(monthly_owner_revenue_share_per_unit)))

    gross_unit_revenue_left_col, gross_unit_revenue_right_col = st.columns([1.8, 1.2])
    gross_unit_revenue_left_col.markdown(
        "Monthly Gross Unit Revenue (minimum rental + per unit revenue share)"
    )
    gross_plus_owner_share = minimum_monthly_gross_unit_rental + monthly_owner_revenue_share_per_unit
    gross_unit_revenue_right_col.markdown(_format_inr(int(gross_plus_owner_share)))

    tds_left_col, tds_right_col = st.columns([1.8, 1.2])
    tds_left_col.markdown("TDS")
    fixed_tds_percentage = tds_right_col.selectbox(
        "TDS",
        options=[10],
        index=0,
        format_func=lambda value: f"{value}%",
        key="revenue_sharing_tds",
        label_visibility="collapsed",
    )

    monthly_net_left_col, monthly_net_right_col = st.columns([1.8, 1.2])
    monthly_net_left_col.markdown("Monthly Net Unit Revenue")
    monthly_net_unit_rental = gross_plus_owner_share * (1 - (fixed_tds_percentage / 100))
    monthly_net_right_col.markdown(_format_inr(int(monthly_net_unit_rental)))
