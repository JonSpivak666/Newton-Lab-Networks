import pytest
import networkx as nx

from algorithms.maximum_flow import solve_maximum_flow
from core.exceptions import AlgorithmExecutionError


def _build_flow_graph():
    """
    S --(10)--> A --(5)--> T
    S --(8)---> B --(7)--> T
    A --(3)---> B
    """
    g = nx.DiGraph()
    g.add_edge("S", "A", capacity=10)
    g.add_edge("S", "B", capacity=8)
    g.add_edge("A", "T", capacity=5)
    g.add_edge("B", "T", capacity=7)
    g.add_edge("A", "B", capacity=3)
    return g


class TestEdmondsKarp:
    def test_flow_value(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        assert result["flow_value"] == 12
        assert result["method"] == "edmonds_karp"

    def test_flow_edges_present(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        assert len(result["flow_edges"]) > 0
        for fe in result["flow_edges"]:
            assert "source" in fe
            assert "target" in fe
            assert "flow" in fe
            assert "capacity" in fe
            assert "usage" in fe

    def test_cut_value_equals_flow(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        assert result["cut_value"] == result["flow_value"]

    def test_cut_edges_present(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        assert len(result["cut_edges"]) > 0

    def test_partition(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        assert "S" in result["reachable"]
        assert "T" in result["non_reachable"]


class TestShortestAugmentingPath:
    def test_flow_value(self):
        result = solve_maximum_flow(
            _build_flow_graph(), "S", "T", method="shortest_augmenting_path"
        )
        assert result["flow_value"] == 12
        assert result["method"] == "shortest_augmenting_path"


class TestPreflowPush:
    def test_flow_value(self):
        result = solve_maximum_flow(
            _build_flow_graph(), "S", "T", method="preflow_push"
        )
        assert result["flow_value"] == 12
        assert result["method"] == "preflow_push"


class TestErrors:
    def test_unsupported_method(self):
        with pytest.raises(AlgorithmExecutionError, match="no soportado"):
            solve_maximum_flow(_build_flow_graph(), "S", "T", method="unknown")

    def test_flow_edge_pairs(self):
        result = solve_maximum_flow(_build_flow_graph(), "S", "T", method="edmonds_karp")
        pairs = result["flow_edge_pairs"]
        assert isinstance(pairs, list)
        assert all(isinstance(p, tuple) and len(p) == 2 for p in pairs)


class TestSimpleGraph:
    def test_single_edge(self):
        g = nx.DiGraph()
        g.add_edge("S", "T", capacity=5)
        result = solve_maximum_flow(g, "S", "T")
        assert result["flow_value"] == 5
