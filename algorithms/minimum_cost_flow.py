import networkx as nx

from core.exceptions import AlgorithmExecutionError


def solve_minimum_cost_flow(graph):
    try:
        working_graph = nx.DiGraph()

        for node, data in graph.nodes(data=True):
            raw_supply = data.get("supply", 0)
            try:
                supply = int(raw_supply)
            except (ValueError, TypeError) as error:
                raise AlgorithmExecutionError(
                    f"Valor de oferta/demanda inválido en nodo '{node}': {raw_supply}"
                ) from error
            working_graph.add_node(node, demand=-supply)

        for u, v, data in graph.edges(data=True):
            try:
                capacity = int(data.get("capacity", 0))
                cost = int(data.get("cost", 0))
            except (ValueError, TypeError) as error:
                raise AlgorithmExecutionError(
                    f"Valor numérico inválido en arco ({u}, {v}): {error}"
                ) from error

            working_graph.add_edge(
                u,
                v,
                capacity=capacity,
                weight=cost,
            )

        flow_dict = nx.min_cost_flow(
            working_graph,
            demand="demand",
            capacity="capacity",
            weight="weight",
        )

        total_cost = nx.cost_of_flow(
            working_graph,
            flow_dict,
            weight="weight",
        )

        flow_edges = []

        for u, targets in flow_dict.items():
            for v, flow in targets.items():
                if flow > 0:
                    original_data = graph[u][v]
                    capacity = original_data.get("capacity", 0)
                    cost = original_data.get("cost", 0)

                    flow_edges.append(
                        {
                            "source": u,
                            "target": v,
                            "flow": flow,
                            "capacity": capacity,
                            "cost": cost,
                            "arc_total_cost": flow * cost,
                        }
                    )

        return {
            "total_cost": total_cost,
            "flow_dict": flow_dict,
            "flow_edges": flow_edges,
            "flow_edge_pairs": [(item["source"], item["target"]) for item in flow_edges],
        }

    except AlgorithmExecutionError:
        raise

    except nx.NetworkXUnfeasible as error:
        raise AlgorithmExecutionError(
            "El problema no es factible. Revisa ofertas, demandas y capacidades."
        ) from error

    except nx.NetworkXUnbounded as error:
        raise AlgorithmExecutionError(
            "El problema no tiene solución acotada. Revisa las capacidades de la red."
        ) from error

    except nx.NetworkXError as error:
        raise AlgorithmExecutionError(
            f"Error de NetworkX al calcular el flujo a costo mínimo: {error}"
        ) from error

    except (ValueError, TypeError) as error:
        raise AlgorithmExecutionError(
            f"Datos inválidos en la red: {error}"
        ) from error