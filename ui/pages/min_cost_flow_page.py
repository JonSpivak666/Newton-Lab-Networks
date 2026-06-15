import pandas as pd
import streamlit as st

from core.exceptions import AlgorithmExecutionError, ExportError, FileImportError, GraphValidationError
from services.graph_service import create_graph_from_dataframes
from services.optimization_service import run_minimum_cost_flow
from services.import_service import (
    load_edges_from_csv,
    load_edges_from_excel,
    load_nodes_from_csv,
    load_nodes_from_excel,
)
from services.export_service import dataframe_to_csv_bytes, dataframe_to_excel_bytes
from ui.input_forms import render_edges_editor, render_nodes_editor
from visualization.plotly_graphs import create_network_plot
from visualization.result_visualizer import visualize_solution


def _get_default_nodes():
    return pd.DataFrame(
        {
            "node": ["S1", "S2", "T1", "T2", "D1", "D2"],
            "supply": [20, 15, 0, 0, -10, -25],
        }
    )


def _get_default_edges():
    return pd.DataFrame(
        {
            "source": ["S1", "S1", "S2", "S2", "T1", "T1", "T2", "T2"],
            "target": ["T1", "T2", "T1", "T2", "D1", "D2", "D1", "D2"],
            "weight": [0] * 8,
            "capacity": [20, 15, 10, 20, 15, 20, 10, 25],
            "cost": [4, 6, 5, 3, 2, 4, 3, 1],
        }
    )


def _load_nodes_file(uploaded_file):
    if uploaded_file is None:
        return _get_default_nodes()

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return load_nodes_from_csv(uploaded_file)

    if file_name.endswith(".xlsx"):
        return load_nodes_from_excel(uploaded_file)

    st.warning("Formato de nodos no soportado. Usa CSV o XLSX.")
    return _get_default_nodes()


def _load_edges_file(uploaded_file):
    if uploaded_file is None:
        return _get_default_edges()

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return load_edges_from_csv(uploaded_file)

    if file_name.endswith(".xlsx"):
        return load_edges_from_excel(uploaded_file)

    st.warning("Formato de arcos no soportado. Usa CSV o XLSX.")
    return _get_default_edges()


def render_min_cost_flow_page():
    st.header("Flujo a costo mínimo")

    st.markdown(
        """
        Este módulo calcula el plan de envío de menor costo en una red dirigida,
        respetando capacidades en los arcos y balances de oferta-demanda en los nodos.
        """
    )

    st.info(
        "Convención del balance: oferta positiva, demanda negativa y nodo de transbordo igual a cero."
    )

    upload_col1, upload_col2 = st.columns(2)

    with upload_col1:
        uploaded_nodes_file = st.file_uploader(
            "Cargar nodos CSV o XLSX",
            type=["csv", "xlsx"],
            key="min_cost_nodes_file_uploader",
        )

    with upload_col2:
        uploaded_edges_file = st.file_uploader(
            "Cargar arcos CSV o XLSX",
            type=["csv", "xlsx"],
            key="min_cost_edges_file_uploader",
        )

    try:
        nodes_source = _load_nodes_file(uploaded_nodes_file)
    except FileImportError as error:
        st.error(f"Error al importar archivo de nodos: {error}")
        return

    try:
        edges_source = _load_edges_file(uploaded_edges_file)
    except FileImportError as error:
        st.error(f"Error al importar archivo de arcos: {error}")
        return

    st.subheader("Nodos: oferta, demanda y transbordo")

    nodes_df = render_nodes_editor(
        default_nodes=nodes_source,
        key="min_cost_nodes_editor",
    )

    st.subheader("Arcos: capacidades y costos")

    edges_df = render_edges_editor(
        default_edges=edges_source,
        key="min_cost_edges_editor",
    )

    try:
        total_supply = nodes_df["supply"].sum()

        st.metric("Balance total oferta-demanda", total_supply)

        graph = create_graph_from_dataframes(
            edges=edges_df,
            nodes=nodes_df,
            directed=True,
        )

        st.subheader("Red original")

        original_fig = create_network_plot(
            graph,
            title="Red dirigida con costos",
            edge_label="cost",
        )

        st.plotly_chart(original_fig, use_container_width=True)

        if st.button("Resolver flujo a costo mínimo", type="primary"):
            result = run_minimum_cost_flow(graph)

            st.success("Flujo a costo mínimo calculado correctamente.")

            st.metric("Costo mínimo total", result["total_cost"])

            st.subheader("Flujos óptimos por arco")

            flow_table = pd.DataFrame(result["flow_edges"])

            if not flow_table.empty:
                flow_table["total_minimum_cost"] = result["total_cost"]

                st.dataframe(flow_table, use_container_width=True)

                csv_data = dataframe_to_csv_bytes(flow_table)
                excel_data = dataframe_to_excel_bytes(
                    flow_table,
                    sheet_name="minimum_cost_flow",
                )

                download_col1, download_col2 = st.columns(2)

                with download_col1:
                    st.download_button(
                        label="Descargar resultado CSV",
                        data=csv_data,
                        file_name="minimum_cost_flow_result.csv",
                        mime="text/csv",
                    )

                with download_col2:
                    st.download_button(
                        label="Descargar resultado Excel",
                        data=excel_data,
                        file_name="minimum_cost_flow_result.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    )
            else:
                st.warning("No se encontraron arcos con flujo positivo.")

            st.subheader("Red con arcos utilizados")

            solution_fig = visualize_solution(
                graph=graph,
                solution_edges=result["flow_edge_pairs"],
                title="Flujo a costo mínimo resaltado",
                edge_label="cost",
            )

            st.plotly_chart(solution_fig, use_container_width=True)

            with st.expander("Ver diccionario de flujo completo"):
                st.json(result["flow_dict"])

    except GraphValidationError as error:
        st.error(f"Error de validación: {error}")

    except AlgorithmExecutionError as error:
        st.error(f"Error al ejecutar el algoritmo: {error}")

    except ExportError as error:
        st.error(f"Error al exportar resultados: {error}")

    except Exception as error:
        st.error(f"Error inesperado: {error}")