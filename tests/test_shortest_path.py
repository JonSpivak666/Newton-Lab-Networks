import pytest
import networkx as nx

from algorithms.shortest_path import solve_shortest_path
from core.exceptions import AlgorithmExecutionError


def _build_graph():
    """Simple weighted directed graph: A->B(1)->C(2)->D(3), A->D(10)."""
    g = nx.DiGraph()
    g.add_edge("A", "B", weight=1)
    g.add_edge("B", "C", weight=2)
    g.add_edge("C", "D", weight=3)
    g.add_edge("A", "D", weight=10)
    return g


class TestDijkstra:
    def test_optimal_path(self):
        result = solve_shortest_path(_build_graph(), "A", "D", method="dijkstra")
        assert result["path"] == ["A", "B", "C", "D"]
        assert result["distance"] == 6
        assert result["method"] == "dijkstra"

    def test_path_edges(self):
        result = solve_shortest_path(_build_graph(), "A", "D", method="dijkstra")
        assert result["path_edges"] == [("A", "B"), ("B", "C"), ("C", "D")]

    def test_direct_edge(self):
        result = solve_shortest_path(_build_graph(), "A", "B", method="dijkstra")
        assert result["path"] == ["A", "B"]
        assert result["distance"] == 1

    def test_same_node(self):
        result = solve_shortest_path(_build_graph(), "A", "A", method="dijkstra")
        assert result["path"] == ["A"]
        assert result["distance"] == 0


class TestBellmanFord:
    def test_optimal_path(self):
        result = solve_shortest_path(_build_graph(), "A", "D", method="bellman_ford")
        assert result["path"] == ["A", "B", "C", "D"]
        assert result["distance"] == 6
        assert result["method"] == "bellman_ford"

    def test_negative_weights(self):
        g = nx.DiGraph()
        g.add_edge("A", "B", weight=4)
        g.add_edge("A", "C", weight=2)
        g.add_edge("C", "B", weight=-3)
        result = solve_shortest_path(g, "A", "B", method="bellman_ford")
        assert result["path"] == ["A", "C", "B"]
        assert result["distance"] == -1


class TestErrors:
    def test_no_path(self):
        g = nx.DiGraph()
        g.add_edge("A", "B", weight=1)
        g.add_node("C")
        with pytest.raises(AlgorithmExecutionError, match="No existe una ruta"):
            solve_shortest_path(g, "A", "C")

    def test_unsupported_method(self):
        with pytest.raises(AlgorithmExecutionError, match="no soportado"):
            solve_shortest_path(_build_graph(), "A", "D", method="unknown")

    def test_default_method_is_dijkstra(self):
        result = solve_shortest_path(_build_graph(), "A", "D")
        assert result["method"] == "dijkstra"
