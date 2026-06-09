import networkx as nx

from core.exceptions import AlgorithmExecutionError


def solve_minimum_cost_flow(graph):
    try:
        working_graph = nx.DiGraph()

        for node, data in graph.nodes(data=True):
            supply = data.get("supply", 0)
            working_graph.add_node(node, demand=-int(supply))

        for u, v, data in graph.edges(data=True):
            capacity = int(data.get("capacity", 0))
            cost = int(data.get("cost", 0))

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

    except nx.NetworkXUnfeasible:
        raise AlgorithmExecutionError(
            "El problema no es factible. Revisa ofertas, demandas y capacidades."
        )

    except Exception as error:
        raise AlgorithmExecutionError(str(error))