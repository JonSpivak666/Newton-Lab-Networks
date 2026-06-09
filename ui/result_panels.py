import pandas as pd
import streamlit as st


def render_metric_panel(title: str, value):
    st.metric(title, value)


def render_edges_table(edges: list[dict], title: str = "Arcos de la solución"):
    st.subheader(title)

    if not edges:
        st.warning("No hay arcos para mostrar.")
        return

    df = pd.DataFrame(edges)
    st.dataframe(df, use_container_width=True)


def render_path(path: list[str]):
    st.subheader("Trayectoria")
    st.write(" → ".join(path))