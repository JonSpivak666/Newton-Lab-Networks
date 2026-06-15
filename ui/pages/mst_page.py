import pandas as pd
import streamlit as st

from services.graph_service import create_graph_from_dataframes
from services.optimization_service import run_minimum_spanning_tree
from ui.input_forms import render_edges_editor
from ui.shared import handle_page_errors, load_file_or_default, render_download_buttons
from visualization.plotly_graphs import create_network_plot
from visualization.result_visualizer import visualize_solution


def _get_default_edges():
    return pd.DataFrame(
        {
            "source": ["A", "A", "A", "B", "B", "C", "C", "D", "E"],
            "target": ["B", "C", "D", "C", "E", "D", "F", "F", "F"],
            "weight": [4, 3, 2, 1, 7, 5, 8, 6, 2],
            "capacity": [0] * 9,
            "cost": [0] * 9,
        }
    )


def render_mst_page():
    st.header("Árbol de expansión mínima")

    st.markdown(
        """
        Este módulo determina un subconjunto de aristas que conecta todos los nodos
        de una red no dirigida, sin formar ciclos y con peso total mínimo.
        """
    )

    uploaded_file = st.file_uploader(
        "Cargar archivo de arcos CSV o XLSX",
        type=["csv", "xlsx"],
        key="mst_file_uploader",
    )

    edges_source = load_file_or_default(uploaded_file, _get_default_edges)

    st.subheader("Datos de la red")

    edges_df = render_edges_editor(
        default_edges=edges_source,
        key="mst_edges_editor",
    )

    method = st.selectbox(
        "Método",
        options=["kruskal", "prim", "boruvka"],
        format_func=lambda value: {
            "kruskal": "Kruskal",
            "prim": "Prim",
            "boruvka": "Borůvka / Sollin",
        }[value],
    )

    _solve_section(edges_df, method)


@handle_page_errors
def _solve_section(edges_df, method):
    graph = create_graph_from_dataframes(
        edges=edges_df,
        directed=False,
    )

    st.subheader("Red original")

    original_fig = create_network_plot(
        graph,
        title="Red no dirigida ponderada",
        edge_label="weight",
    )

    st.plotly_chart(original_fig, use_container_width=True)

    if st.button("Resolver árbol de expansión mínima", type="primary"):
        result = run_minimum_spanning_tree(
            graph=graph,
            method=method,
        )

        st.success("Árbol de expansión mínima encontrado correctamente.")

        metric_col1, metric_col2 = st.columns(2)

        with metric_col1:
            st.metric("Peso total mínimo", result["total_weight"])

        with metric_col2:
            st.metric("Número de aristas", len(result["selected_edges"]))

        st.subheader("Árbol de expansión mínima")

        solution_fig = visualize_solution(
            graph=graph,
            solution_edges=result["selected_edge_pairs"],
            title="Árbol de expansión mínima resaltado",
            edge_label="weight",
        )

        st.plotly_chart(solution_fig, use_container_width=True)

        result_table = pd.DataFrame(
            [
                {
                    "source": u,
                    "target": v,
                    "weight": data.get("weight", 0),
                }
                for u, v, data in result["selected_edges"]
            ]
        )

        result_table["order"] = range(1, len(result_table) + 1)
        result_table["method"] = result["method"]
        result_table["total_weight"] = result["total_weight"]

        st.subheader("Aristas seleccionadas")

        st.dataframe(result_table, use_container_width=True)

        render_download_buttons(
            result_table,
            csv_filename="minimum_spanning_tree_result.csv",
            excel_filename="minimum_spanning_tree_result.xlsx",
            sheet_name="minimum_spanning_tree",
        )
