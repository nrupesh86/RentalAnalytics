import plotly.express as px
import streamlit as st


def render_rental_comparison_chart(projection_df) -> None:
    if projection_df.empty:
        st.info("No projection data available for chart.")
        return

    fig = px.line(
        projection_df,
        x="month",
        y="accumulated_net_rental",
        color="scenario",
        markers=True,
        title="Accumulated Net Unit Rental by Month",
        custom_data=[
            "gross_rental",
            "net_rental",
            "rental_increment_pct",
            "accumulated_net_rental",
        ],
    )

    fig.update_traces(
        hovertemplate=(
            "<b>%{fullData.name}</b><br>"
            "Month: %{x|%b %Y}<br>"
            "Gross Rental: ₹%{customdata[0]:,.0f}<br>"
            "Net Rental: ₹%{customdata[1]:,.0f}<br>"
            "Rental Increment: %{customdata[2]:.1f}%<br>"
            "Accumulated Net Rental: ₹%{customdata[3]:,.0f}<extra></extra>"
        )
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Accumulated Net Unit Rental (₹)",
        legend_title="Comparison",
    )

    st.plotly_chart(fig, width='stretch')
