import pandas as pd

from core.graph_model import GraphInputData, GraphModel
from core.validators import validate_edges_dataframe, validate_nodes_dataframe


def create_graph_from_dataframes(
    edges: pd.DataFrame,
    nodes: pd.DataFrame | None = None,
    directed: bool = True,
):
    validate_edges_dataframe(edges)

    if nodes is not None and not nodes.empty:
        validate_nodes_dataframe(nodes)

    data = GraphInputData(
        edges=edges,
        nodes=nodes,
        directed=directed,
    )

    return GraphModel(data).get_graph()