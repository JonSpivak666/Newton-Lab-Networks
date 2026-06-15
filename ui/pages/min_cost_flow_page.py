import pandas as pd
import streamlit as st

from services.graph_service import create_graph_from_dataframes
from services.import_service import load_nodes_from_csv, load_nodes_from_excel
from services.optimization_service import run_minimum_cost_flow
from ui.input_forms import render_edges_editor, render_nodes_editor
from ui.shared import handle_page_errors, load_file_or_default, render_download_buttons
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

    nodes_source = load_file_or_default(
        uploaded_nodes_file,
        _get_default_nodes,
        csv_loader=load_nodes_from_csv,
        excel_loader=load_nodes_from_excel,
        unsupported_msg="Formato de nodos no soportado. Usa CSV o XLSX.",
    )
    edges_source = load_file_or_default(
        uploaded_edges_file,
        _get_default_edges,
        unsupported_msg="Formato de arcos no soportado. Usa CSV o XLSX.",
    )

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

    _solve_section(edges_df, nodes_df)


@handle_page_errors
def _solve_section(edges_df, nodes_df):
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

            render_download_buttons(
                flow_table,
                csv_filename="minimum_cost_flow_result.csv",
                excel_filename="minimum_cost_flow_result.xlsx",
                sheet_name="minimum_cost_flow",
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
