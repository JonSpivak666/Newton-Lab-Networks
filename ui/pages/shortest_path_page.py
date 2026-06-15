import pandas as pd
import streamlit as st

from core.exceptions import AlgorithmExecutionError, ExportError, FileImportError, GraphValidationError
from services.graph_service import create_graph_from_dataframes
from services.optimization_service import run_shortest_path
from services.import_service import load_edges_from_csv, load_edges_from_excel
from services.export_service import dataframe_to_csv_bytes, dataframe_to_excel_bytes
from ui.input_forms import render_edges_editor
from ui.result_panels import render_path
from visualization.result_visualizer import visualize_solution
from visualization.plotly_graphs import create_network_plot


def _get_default_edges():
    return pd.DataFrame(
        {
            "source": ["A", "A", "B", "B", "C", "D"],
            "target": ["B", "C", "C", "D", "D", "E"],
            "weight": [4, 2, 1, 5, 8, 2],
            "capacity": [0, 0, 0, 0, 0, 0],
            "cost": [0, 0, 0, 0, 0, 0],
        }
    )


def _load_edges_file(uploaded_file):
    if uploaded_file is None:
        return _get_default_edges()

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return load_edges_from_csv(uploaded_file)

    if file_name.endswith(".xlsx"):
        return load_edges_from_excel(uploaded_file)

    st.warning("Formato no soportado. Usa CSV o XLSX.")
    return _get_default_edges()


def render_shortest_path_page():
    st.header("Ruta más corta")

    st.markdown(
        """
        Este módulo resuelve el problema de encontrar una trayectoria de costo mínimo
        entre un nodo origen y un nodo destino dentro de una red ponderada.
        """
    )

    uploaded_file = st.file_uploader(
        "Cargar archivo de arcos CSV o XLSX",
        type=["csv", "xlsx"],
        key="shortest_path_file_uploader",
    )

    try:
        edges_source = _load_edges_file(uploaded_file)
    except FileImportError as error:
        st.error(f"Error al importar archivo: {error}")
        return

    st.subheader("Datos de la red")

    edges_df = render_edges_editor(
        default_edges=edges_source,
        key="shortest_path_edges_editor",
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        method = st.selectbox(
            "Método",
            options=["dijkstra", "bellman_ford"],
            format_func=lambda value: {
                "dijkstra": "Dijkstra",
                "bellman_ford": "Bellman-Ford",
            }[value],
        )

    try:
        graph = create_graph_from_dataframes(
            edges=edges_df,
            directed=True,
        )

        nodes = list(graph.nodes())

        with col2:
            source = st.selectbox("Nodo origen", options=nodes)

        with col3:
            target = st.selectbox("Nodo destino", options=nodes, index=len(nodes) - 1)

        st.subheader("Red original")

        original_fig = create_network_plot(
            graph,
            title="Red ponderada",
            edge_label="weight",
        )

        st.plotly_chart(original_fig, use_container_width=True)

        if st.button("Resolver ruta más corta", type="primary"):
            result = run_shortest_path(
                graph=graph,
                source=source,
                target=target,
                method=method,
            )

            st.success("Solución encontrada correctamente.")

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:
                st.metric("Distancia mínima", result["distance"])

            with metric_col2:
                st.metric("Número de arcos en la ruta", len(result["path_edges"]))

            render_path(result["path"])

            solution_fig = visualize_solution(
                graph=graph,
                solution_edges=result["path_edges"],
                title="Ruta más corta resaltada",
                edge_label="weight",
            )

            st.plotly_chart(solution_fig, use_container_width=True)

            result_table = pd.DataFrame(
                result["path_edges"],
                columns=["source", "target"],
            )

            result_table["order"] = range(1, len(result_table) + 1)
            result_table["method"] = result["method"]
            result_table["total_distance"] = result["distance"]

            st.subheader("Arcos seleccionados")

            st.dataframe(result_table, use_container_width=True)

            csv_data = dataframe_to_csv_bytes(result_table)
            excel_data = dataframe_to_excel_bytes(result_table, sheet_name="shortest_path")

            download_col1, download_col2 = st.columns(2)

            with download_col1:
                st.download_button(
                    label="Descargar resultado CSV",
                    data=csv_data,
                    file_name="shortest_path_result.csv",
                    mime="text/csv",
                )

            with download_col2:
                st.download_button(
                    label="Descargar resultado Excel",
                    data=excel_data,
                    file_name="shortest_path_result.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                )

    except GraphValidationError as error:
        st.error(f"Error de validación: {error}")

    except AlgorithmExecutionError as error:
        st.error(f"Error al ejecutar el algoritmo: {error}")

    except ExportError as error:
        st.error(f"Error al exportar resultados: {error}")

    except Exception as error:
        st.error(f"Error inesperado: {error}")