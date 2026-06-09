import networkx as nx
import plotly.graph_objects as go


def create_network_plot(
    graph,
    highlighted_edges=None,
    title="Red",
    layout="spring",
    edge_label="weight",
):
    highlighted_edges = highlighted_edges or []

    highlighted_set = set()
    for u, v in highlighted_edges:
        highlighted_set.add((u, v))
        highlighted_set.add((v, u))

    if layout == "kamada_kawai":
        positions = nx.kamada_kawai_layout(graph)
    elif layout == "circular":
        positions = nx.circular_layout(graph)
    else:
        positions = nx.spring_layout(graph, seed=42)

    edge_x = []
    edge_y = []

    highlighted_x = []
    highlighted_y = []

    edge_annotations = []

    for u, v, data in graph.edges(data=True):
        x0, y0 = positions[u]
        x1, y1 = positions[v]

        if (u, v) in highlighted_set:
            highlighted_x.extend([x0, x1, None])
            highlighted_y.extend([y0, y1, None])
        else:
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])

        edge_annotations.append(
            dict(
                x=(x0 + x1) / 2,
                y=(y0 + y1) / 2,
                text=str(data.get(edge_label, "")),
                showarrow=False,
                font=dict(size=12),
            )
        )

    node_x = []
    node_y = []
    node_text = []

    for node in graph.nodes():
        x, y = positions[node]
        node_x.append(x)
        node_y.append(y)
        node_text.append(str(node))

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        line=dict(width=1),
        hoverinfo="none",
        mode="lines",
        name="Arcos",
    )

    highlighted_trace = go.Scatter(
        x=highlighted_x,
        y=highlighted_y,
        line=dict(width=5),
        hoverinfo="none",
        mode="lines",
        name="Solución",
    )

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=node_text,
        textposition="top center",
        hoverinfo="text",
        marker=dict(
            size=28,
            line=dict(width=2),
        ),
        name="Nodos",
    )

    fig = go.Figure(
        data=[edge_trace, highlighted_trace, node_trace],
        layout=go.Layout(
            title=title,
            showlegend=True,
            hovermode="closest",
            margin=dict(b=20, l=20, r=20, t=50),
            annotations=edge_annotations,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        ),
    )

    return fig