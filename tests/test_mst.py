import pytest
import networkx as nx

from algorithms.minimum_spanning_tree import solve_minimum_spanning_tree
from core.exceptions import AlgorithmExecutionError


def _build_undirected():
    g = nx.Graph()
    g.add_edge("A", "B", weight=1)
    g.add_edge("B", "C", weight=2)
    g.add_edge("A", "C", weight=3)
    g.add_edge("C", "D", weight=4)
    return g


class TestKruskal:
    def test_total_weight(self):
        result = solve_minimum_spanning_tree(_build_undirected(), method="kruskal")
        assert result["total_weight"] == 7  # 1 + 2 + 4
        assert result["method"] == "kruskal"

    def test_edge_count(self):
        result = solve_minimum_spanning_tree(_build_undirected(), method="kruskal")
        assert len(result["selected_edges"]) == 3  # |V| - 1

    def test_selected_edge_pairs(self):
        result = solve_minimum_spanning_tree(_build_undirected(), method="kruskal")
        pairs = result["selected_edge_pairs"]
        assert len(pairs) == 3
        pair_set = {tuple(sorted(p)) for p in pairs}
        assert ("A", "B") in pair_set
        assert ("B", "C") in pair_set
        assert ("C", "D") in pair_set


class TestPrim:
    def test_total_weight(self):
        result = solve_minimum_spanning_tree(_build_undirected(), method="prim")
        assert result["total_weight"] == 7
        assert result["method"] == "prim"


class TestBoruvka:
    def test_total_weight(self):
        result = solve_minimum_spanning_tree(_build_undirected(), method="boruvka")
        assert result["total_weight"] == 7
        assert result["method"] == "boruvka"


class TestDirectedConversion:
    def test_directed_graph_converted(self):
        g = nx.DiGraph()
        g.add_edge("A", "B", weight=1)
        g.add_edge("B", "C", weight=2)
        g.add_edge("A", "C", weight=5)
        result = solve_minimum_spanning_tree(g, method="kruskal")
        assert result["total_weight"] == 3


class TestDisconnected:
    def test_disconnected_raises(self):
        g = nx.Graph()
        g.add_edge("A", "B", weight=1)
        g.add_node("C")
        with pytest.raises(AlgorithmExecutionError, match="no es conexa"):
            solve_minimum_spanning_tree(g)


class TestDefaultMethod:
    def test_default_is_kruskal(self):
        result = solve_minimum_spanning_tree(_build_undirected())
        assert result["method"] == "kruskal"
