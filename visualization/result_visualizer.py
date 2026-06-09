from visualization.plotly_graphs import create_network_plot


def visualize_solution(
    graph,
    solution_edges,
    title="Solución de la red",
    edge_label="weight",
):
    return create_network_plot(
        graph=graph,
        highlighted_edges=solution_edges,
        title=title,
        edge_label=edge_label,
    )