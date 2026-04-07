import streamlit as st

from tabs.t1_rental_projection_comparison import render_tab as render_rental_projection_tab
from tabs.t2_full_owner_maintenance import render_tab as render_full_owner_maintenance_tab
from tabs.t3_profit_sharing_vendor import render_tab as render_profit_sharing_model_tab


def render_app() -> None:
    st.set_page_config(page_title="Wave Suites Rental Analytics", layout="wide")
    st.title("Wave Suites Rental Analytics")
    st.sidebar.empty()

    tab1, tab2, tab3 = st.tabs(["Rental Projection Comparison", "Full Owner Maintenance", "Revenue Sharing Model"])
    with tab1:
        render_rental_projection_tab()
    with tab2:
        render_full_owner_maintenance_tab()
    with tab3:
        render_profit_sharing_model_tab()


if __name__ == "__main__":
    render_app()