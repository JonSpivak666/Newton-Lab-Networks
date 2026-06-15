import pandas as pd
import streamlit as st

from core.exceptions import AlgorithmExecutionError, ExportError, FileImportError, GraphValidationError
from services.graph_service import create_graph_from_dataframes
from services.optimization_service import run_maximum_flow
from services.import_service import load_edges_from_csv, load_edges_from_excel
from services.export_service import dataframe_to_csv_bytes, dataframe_to_excel_bytes
from ui.input_forms import render_edges_editor
from visualization.plotly_graphs import create_network_plot
from visualization.result_visualizer import visualize_solution


def _get_default_edges():
    return pd.DataFrame(
        {
            "source": ["S", "S", "A", "A", "B", "B", "C", "D"],
            "target": ["A", "B", "C", "D", "A", "D", "T", "T"],
            "weight": [0] * 8,
            "capacity": [10, 8, 5, 5, 3, 10, 7, 10],
            "cost": [0] * 8,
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


def render_max_flow_page():
    st.header("Flujo máximo")

    st.markdown(
        """
        Este módulo calcula la mayor cantidad de flujo que puede enviarse desde
        una fuente hasta un sumidero respetando las capacidades de los arcos.
        """
    )

    uploaded_file = st.file_uploader(
        "Cargar archivo de arcos CSV o XLSX",
        type=["csv", "xlsx"],
        key="max_flow_file_uploader",
    )

    try:
        edges_source = _load_edges_file(uploaded_file)
    except FileImportError as error:
        st.error(f"Error al importar archivo: {error}")
        return

    st.subheader("Datos de la red")

    edges_df = render_edges_editor(
        default_edges=edges_source,
        key="max_flow_edges_editor",
    )

    method = st.selectbox(
        "Método",
        options=[
            "edmonds_karp",
            "shortest_augmenting_path",
            "preflow_push",
        ],
        format_func=lambda value: {
            "edmonds_karp": "Edmonds-Karp",
            "shortest_augmenting_path": "Shortest Augmenting Path",
            "preflow_push": "Preflow-Push",
        }[value],
    )

    try:
        graph = create_graph_from_dataframes(
            edges=edges_df,
            directed=True,
        )

        nodes = list(graph.nodes())

        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox(
                "Nodo fuente",
                options=nodes,
                index=0,
            )

        with col2:
            sink = st.selectbox(
                "Nodo sumidero",
                options=nodes,
                index=len(nodes) - 1,
            )

        st.subheader("Red original")

        original_fig = create_network_plot(
            graph,
            title="Red dirigida con capacidades",
            edge_label="capacity",
        )

        st.plotly_chart(original_fig, use_container_width=True)

        if st.button("Resolver flujo máximo", type="primary"):
            result = run_maximum_flow(
                graph=graph,
                source=source,
                sink=sink,
                method=method,
            )

            st.success("Flujo máximo calculado correctamente.")

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:
                st.metric("Flujo máximo", result["flow_value"])

            with metric_col2:
                st.metric("Valor del corte mínimo", result["cut_value"])

            st.subheader("Arcos con flujo positivo")

            flow_table = pd.DataFrame(result["flow_edges"])

            if not flow_table.empty:
                flow_table["usage_percent"] = flow_table["usage"] * 100
                flow_table["method"] = result["method"]
                flow_table["maximum_flow"] = result["flow_value"]
                flow_table["minimum_cut_value"] = result["cut_value"]

                st.dataframe(flow_table, use_container_width=True)

                csv_data = dataframe_to_csv_bytes(flow_table)
                excel_data = dataframe_to_excel_bytes(
                    flow_table,
                    sheet_name="maximum_flow",
                )

                download_col1, download_col2 = st.columns(2)

                with download_col1:
                    st.download_button(
                        label="Descargar flujos CSV",
                        data=csv_data,
                        file_name="maximum_flow_result.csv",
                        mime="text/csv",
                    )

                with download_col2:
                    st.download_button(
                        label="Descargar flujos Excel",
                        data=excel_data,
                        file_name="maximum_flow_result.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    )
            else:
                st.warning("No se encontró flujo positivo en los arcos.")

            st.subheader("Red con flujo óptimo resaltado")

            solution_fig = visualize_solution(
                graph=graph,
                solution_edges=result["flow_edge_pairs"],
                title="Flujo máximo resaltado",
                edge_label="capacity",
            )

            st.plotly_chart(solution_fig, use_container_width=True)

            st.subheader("Corte mínimo")

            cut_edges_table = pd.DataFrame(
                result["cut_edges"],
                columns=["source", "target"],
            )

            st.write("Conjunto alcanzable desde la fuente:")
            st.write(result["reachable"])

            st.write("Conjunto no alcanzable:")
            st.write(result["non_reachable"])

            if not cut_edges_table.empty:
                st.dataframe(cut_edges_table, use_container_width=True)

                cut_csv_data = dataframe_to_csv_bytes(cut_edges_table)
                cut_excel_data = dataframe_to_excel_bytes(
                    cut_edges_table,
                    sheet_name="minimum_cut",
                )

                cut_col1, cut_col2 = st.columns(2)

                with cut_col1:
                    st.download_button(
                        label="Descargar corte mínimo CSV",
                        data=cut_csv_data,
                        file_name="minimum_cut_result.csv",
                        mime="text/csv",
                    )

                with cut_col2:
                    st.download_button(
                        label="Descargar corte mínimo Excel",
                        data=cut_excel_data,
                        file_name="minimum_cut_result.xlsx",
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