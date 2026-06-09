import networkx as nx

from core.exceptions import AlgorithmExecutionError


def solve_shortest_path(graph, source, target, method="dijkstra"):
    try:
        if method == "dijkstra":
            path = nx.dijkstra_path(
                graph,
                source=source,
                target=target,
                weight="weight",
            )

            distance = nx.dijkstra_path_length(
                graph,
                source=source,
                target=target,
                weight="weight",
            )

        elif method == "bellman_ford":
            path = nx.bellman_ford_path(
                graph,
                source=source,
                target=target,
                weight="weight",
            )

            distance = nx.bellman_ford_path_length(
                graph,
                source=source,
                target=target,
                weight="weight",
            )

        else:
            raise AlgorithmExecutionError(
                f"Método no soportado para ruta más corta: {method}"
            )

        return {
            "path": path,
            "distance": distance,
            "path_edges": list(zip(path[:-1], path[1:])),
            "method": method,
        }

    except nx.NetworkXNoPath:
        raise AlgorithmExecutionError(
            f"No existe una ruta entre el nodo {source} y el nodo {target}."
        )

    except Exception as error:
        raise AlgorithmExecutionError(str(error))