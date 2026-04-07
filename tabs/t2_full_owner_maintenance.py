import streamlit as st


def _format_inr(value: int) -> str:
    return f"₹{value:,.0f}"


def _build_options(default_value: int, step: int) -> list[int]:
    upper_bound = max(default_value + (step * 10), 300000)
    return list(range(0, upper_bound + step, step))


def render_tab() -> None:
    st.subheader("Estimated Monthly Cost Overheads (Entire Building)")

    header_left, header_right = st.columns([1.8, 1.2])
    header_left.markdown("**Expense Item**")
    header_right.markdown("**Estimated Monthly Cost**")

    expense_rows = [
        {"label": "Electricity", "default": 120000, "step": 10000},
        {"label": "Water & Sewage", "default": 40000, "step": 5000},
        {"label": "Staff (Manager + Reception + Housekeeping)", "default": 200000, "step": 10000},
        {
            "label": "Maintenance/Technicians (Electricity, Lifts, Water/Plumbing)",
            "default": 50000,
            "step": 5000,
        },
        {"label": "Marketing", "default": 100000, "step": 10000},
    ]

    total_estimated_cost = 0

    for idx, row in enumerate(expense_rows):
        left_col, right_col = st.columns([1.8, 1.2])

        with left_col:
            st.markdown(row["label"])

        with right_col:
            options = _build_options(row["default"], row["step"])
            selected_cost = st.selectbox(
                f"Estimated Cost {idx + 1}",
                options=options,
                index=options.index(row["default"]),
                format_func=_format_inr,
                key=f"owner_maintenance_cost_{idx}",
                label_visibility="collapsed",
            )
            total_estimated_cost += selected_cost

    total_left_col, total_right_col = st.columns([1.8, 1.2])
    total_left_col.markdown(
        '<span style="color:#ff0000; font-weight:700;">Total Estimated Monthly Cost</span>',
        unsafe_allow_html=True,
    )
    total_right_col.markdown(
        f'<span style="color:#ff0000; font-weight:700;">{_format_inr(total_estimated_cost)}</span>',
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.subheader("Revenue Estimates")

    revenue_left_col, revenue_right_col = st.columns([1.8, 1.2])
    revenue_left_col.markdown("Estimated daily revenue per unit (after taxes, platform commissions etc.,)")

    revenue_options = list(range(1500, 4001, 100))
    estimated_revenue_per_unit = revenue_right_col.selectbox(
        "Estimated revenue per unit",
        options=revenue_options,
        index=revenue_options.index(2000),
        format_func=_format_inr,
        key="estimated_revenue_per_unit",
        label_visibility="collapsed",
    )

    units_left_col, units_right_col = st.columns([1.8, 1.2])
    units_left_col.markdown("No. of units")
    number_of_units = units_right_col.selectbox(
        "No. of units",
        options=[40],
        index=0,
        key="number_of_units",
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
        key="occupancy_rate",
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

    monthly_margin_estimate = monthly_revenue_estimate - total_estimated_cost
    monthly_margin_left_col, monthly_margin_right_col = st.columns([1.8, 1.2])
    monthly_margin_left_col.markdown(
        '<span style="color:#ffff00; font-weight:700;">Monthly (30 days) margin estimate (Entire building)</span>',
        unsafe_allow_html=True,
    )
    monthly_margin_right_col.markdown(
        f'<span style="color:#ffff00; font-weight:700;">{_format_inr(int(monthly_margin_estimate))}</span>',
        unsafe_allow_html=True,
    )

    monthly_margin_per_unit = monthly_margin_estimate / number_of_units
    monthly_margin_unit_left_col, monthly_margin_unit_right_col = st.columns([1.8, 1.2])
    monthly_margin_unit_left_col.markdown(
        '<span style="color:#39FF14; font-weight:700;">Monthly (30 days) margin estimate (Per unit)</span><br><span style="color:#39FF14; font-size:0.8em;">(since it\'s fully owner maintained, TDS may or may not be there - but there could be additional tax deductions based on each owner\'s individual accounting. Accountant consultation is required for final accurate calculations)</span>',
        unsafe_allow_html=True,
    )
    monthly_margin_unit_right_col.markdown(
        f'<span style="color:#39FF14; font-weight:700;">{_format_inr(int(monthly_margin_per_unit))}</span>',
        unsafe_allow_html=True,
    )
