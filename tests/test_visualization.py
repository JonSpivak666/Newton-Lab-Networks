import networkx as nx
import plotly.graph_objects as go

from visualization.networkx_layouts import get_graph_layout
from visualization.plotly_graphs import create_network_plot
from visualization.result_visualizer import visualize_solution


def _sample_graph():
    g = nx.DiGraph()
    g.add_edge("A", "B", weight=1)
    g.add_edge("B", "C", weight=2)
    g.add_edge("A", "C", weight=5)
    return g


# ---------------------------------------------------------------------------
# networkx_layouts
# ---------------------------------------------------------------------------

class TestGetGraphLayout:
    def test_spring(self):
        pos = get_graph_layout(_sample_graph(), "spring")
        assert set(pos.keys()) == {"A", "B", "C"}
        assert len(pos["A"]) == 2

    def test_circular(self):
        pos = get_graph_layout(_sample_graph(), "circular")
        assert set(pos.keys()) == {"A", "B", "C"}

    def test_kamada_kawai(self):
        pos = get_graph_layout(_sample_graph(), "kamada_kawai")
        assert set(pos.keys()) == {"A", "B", "C"}

    def test_shell(self):
        pos = get_graph_layout(_sample_graph(), "shell")
        assert set(pos.keys()) == {"A", "B", "C"}

    def test_unknown_defaults_to_spring(self):
        pos = get_graph_layout(_sample_graph(), "nonexistent")
        assert set(pos.keys()) == {"A", "B", "C"}


# ---------------------------------------------------------------------------
# plotly_graphs
# ---------------------------------------------------------------------------

class TestCreateNetworkPlot:
    def test_returns_figure(self):
        fig = create_network_plot(_sample_graph())
        assert isinstance(fig, go.Figure)

    def test_with_highlighted_edges(self):
        fig = create_network_plot(
            _sample_graph(), highlighted_edges=[("A", "B")], title="Test"
        )
        assert isinstance(fig, go.Figure)
        assert fig.layout.title.text == "Test"

    def test_kamada_kawai_layout(self):
        fig = create_network_plot(_sample_graph(), layout="kamada_kawai")
        assert isinstance(fig, go.Figure)

    def test_circular_layout(self):
        fig = create_network_plot(_sample_graph(), layout="circular")
        assert isinstance(fig, go.Figure)

    def test_edge_label(self):
        fig = create_network_plot(_sample_graph(), edge_label="capacity")
        assert isinstance(fig, go.Figure)

    def test_traces_count(self):
        fig = create_network_plot(_sample_graph())
        assert len(fig.data) == 3  # edges, highlighted, nodes


# ---------------------------------------------------------------------------
# result_visualizer
# ---------------------------------------------------------------------------

class TestVisualizeSolution:
    def test_returns_figure(self):
        fig = visualize_solution(
            _sample_graph(),
            solution_edges=[("A", "B")],
            title="Solution",
        )
        assert isinstance(fig, go.Figure)

    def test_custom_edge_label(self):
        fig = visualize_solution(
            _sample_graph(),
            solution_edges=[],
            edge_label="capacity",
        )
        assert isinstance(fig, go.Figure)
