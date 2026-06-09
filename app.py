import streamlit as st

from config.settings import APP_NAME, APP_DESCRIPTION
from ui.sidebar import render_sidebar
from ui.pages.shortest_path_page import render_shortest_path_page
from ui.pages.mst_page import render_mst_page
from ui.pages.max_flow_page import render_max_flow_page
from ui.pages.min_cost_flow_page import render_min_cost_flow_page


st.set_page_config(
    page_title=APP_NAME,
    page_icon="🕸️",
    layout="wide",
)

st.title(APP_NAME)
st.caption(APP_DESCRIPTION)

selected_problem = render_sidebar()

if selected_problem == "shortest_path":
    render_shortest_path_page()

elif selected_problem == "minimum_spanning_tree":
    render_mst_page()

elif selected_problem == "maximum_flow":
    render_max_flow_page()

elif selected_problem == "minimum_cost_flow":
    render_min_cost_flow_page()