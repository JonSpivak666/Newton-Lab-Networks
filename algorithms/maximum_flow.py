import networkx as nx

from core.exceptions import AlgorithmExecutionError


def solve_maximum_flow(graph, source, sink, method="edmonds_karp"):
    try:
        if method == "edmonds_karp":
            flow_value, flow_dict = nx.maximum_flow(
                graph,
                source,
                sink,
                capacity="capacity",
                flow_func=nx.algorithms.flow.edmonds_karp,
            )

        elif method == "shortest_augmenting_path":
            flow_value, flow_dict = nx.maximum_flow(
                graph,
                source,
                sink,
                capacity="capacity",
                flow_func=nx.algorithms.flow.shortest_augmenting_path,
            )

        elif method == "preflow_push":
            flow_value, flow_dict = nx.maximum_flow(
                graph,
                source,
                sink,
                capacity="capacity",
                flow_func=nx.algorithms.flow.preflow_push,
            )

        else:
            raise AlgorithmExecutionError(
                f"Método no soportado para flujo máximo: {method}"
            )

        flow_edges = []

        for u, targets in flow_dict.items():
            for v, flow in targets.items():
                if flow > 0:
                    capacity = graph[u][v].get("capacity", 0)
                    flow_edges.append(
                        {
                            "source": u,
                            "target": v,
                            "flow": flow,
                            "capacity": capacity,
                            "usage": flow / capacity if capacity > 0 else 0,
                        }
                    )

        cut_value, partition = nx.minimum_cut(
            graph,
            source,
            sink,
            capacity="capacity",
        )

        reachable, non_reachable = partition

        cut_edges = [
            (u, v)
            for u in reachable
            for v in graph.successors(u)
            if v in non_reachable
        ]

        return {
            "flow_value": flow_value,
            "flow_dict": flow_dict,
            "flow_edges": flow_edges,
            "flow_edge_pairs": [(item["source"], item["target"]) for item in flow_edges],
            "cut_value": cut_value,
            "cut_edges": cut_edges,
            "reachable": list(reachable),
            "non_reachable": list(non_reachable),
            "method": method,
        }

    except AlgorithmExecutionError:
        raise

    except nx.NetworkXUnbounded as error:
        raise AlgorithmExecutionError(
            f"El flujo es ilimitado en la red: {error}"
        ) from error

    except nx.NetworkXError as error:
        raise AlgorithmExecutionError(
            f"Error de NetworkX al calcular el flujo máximo: {error}"
        ) from error

    except (ValueError, TypeError) as error:
        raise AlgorithmExecutionError(
            f"Datos inválidos en la red: {error}"
        ) from error