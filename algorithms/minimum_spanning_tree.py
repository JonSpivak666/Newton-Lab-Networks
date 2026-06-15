import networkx as nx

from core.exceptions import AlgorithmExecutionError


def solve_minimum_spanning_tree(graph, method="kruskal"):
    try:
        if graph.is_directed():
            graph = graph.to_undirected()

        if not nx.is_connected(graph):
            raise AlgorithmExecutionError(
                "La red no es conexa. No existe árbol de expansión que conecte todos los nodos."
            )

        tree = nx.minimum_spanning_tree(
            graph,
            weight="weight",
            algorithm=method,
        )

        total_weight = tree.size(weight="weight")

        selected_edges = list(tree.edges(data=True))

        return {
            "tree": tree,
            "total_weight": total_weight,
            "selected_edges": selected_edges,
            "selected_edge_pairs": [(u, v) for u, v, _ in selected_edges],
            "method": method,
        }

    except AlgorithmExecutionError:
        raise

    except nx.NetworkXError as error:
        raise AlgorithmExecutionError(
            f"Error de NetworkX al calcular el árbol de expansión mínima: {error}"
        ) from error

    except (ValueError, TypeError) as error:
        raise AlgorithmExecutionError(
            f"Datos inválidos en la red: {error}"
        ) from error