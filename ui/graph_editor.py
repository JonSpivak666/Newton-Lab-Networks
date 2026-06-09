import pandas as pd
import streamlit as st


def render_graph_input_section(
    default_edges: pd.DataFrame,
    directed: bool = True,
    key: str = "graph_editor",
):
    st.subheader("Editor de red")

    st.caption(
        "Cada fila representa un arco de la red. "
        "source es el nodo origen y target el nodo destino."
    )

    edges_df = st.data_editor(
        default_edges,
        num_rows="dynamic",
        use_container_width=True,
        key=key,
    )

    graph_type = "dirigida" if directed else "no dirigida"
    st.info(f"Tipo de red actual: {graph_type}")

    return edges_df