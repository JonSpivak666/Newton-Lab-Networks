import networkx as nx


def get_graph_layout(graph, layout_name="spring"):
    if layout_name == "circular":
        return nx.circular_layout(graph)

    if layout_name == "kamada_kawai":
        return nx.kamada_kawai_layout(graph)

    if layout_name == "shell":
        return nx.shell_layout(graph)

    return nx.spring_layout(graph, seed=42)