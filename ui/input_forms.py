import pandas as pd
import streamlit as st


def render_edges_editor(default_edges: pd.DataFrame, key: str):
    return st.data_editor(
        default_edges,
        num_rows="dynamic",
        use_container_width=True,
        key=key,
    )


def render_nodes_editor(default_nodes: pd.DataFrame, key: str):
    return st.data_editor(
        default_nodes,
        num_rows="dynamic",
        use_container_width=True,
        key=key,
    )