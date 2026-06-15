from dataclasses import dataclass
from typing import Optional

import networkx as nx
import pandas as pd

from core.exceptions import GraphValidationError


@dataclass
class GraphInputData:
    edges: pd.DataFrame
    nodes: Optional[pd.DataFrame] = None
    directed: bool = True


class GraphModel:
    def __init__(self, data: GraphInputData):
        self.data = data
        self.graph = self._build_graph()

    def _build_graph(self):
        graph = nx.DiGraph() if self.data.directed else nx.Graph()

        if self.data.nodes is not None and not self.data.nodes.empty:
            for idx, row in self.data.nodes.iterrows():
                node = str(row["node"])
                try:
                    supply = float(row.get("supply", 0))
                except (ValueError, TypeError) as error:
                    raise GraphValidationError(
                        f"Valor de oferta/demanda inválido en nodo '{node}' "
                        f"(fila {idx}): {row.get('supply')}"
                    ) from error
                graph.add_node(node, supply=supply)

        for idx, row in self.data.edges.iterrows():
            source = str(row["source"])
            target = str(row["target"])

            try:
                attributes = {
                    "weight": float(row.get("weight", 1)),
                    "capacity": float(row.get("capacity", 0)),
                    "cost": float(row.get("cost", 0)),
                }
            except (ValueError, TypeError) as error:
                raise GraphValidationError(
                    f"Valor numérico inválido en arco ({source}, {target}) "
                    f"(fila {idx}): {error}"
                ) from error

            graph.add_edge(source, target, **attributes)

        return graph

    def get_graph(self):
        return self.graph

    def nodes(self):
        return list(self.graph.nodes())

    def edges(self):
        return list(self.graph.edges(data=True))