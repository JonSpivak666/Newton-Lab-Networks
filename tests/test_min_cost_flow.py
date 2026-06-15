import pytest
import networkx as nx

from algorithms.minimum_cost_flow import solve_minimum_cost_flow
from core.exceptions import AlgorithmExecutionError


def _build_mcf_graph():
    """
    A (supply=10) --(cap=15, cost=2)--> B (supply=-10)
    """
    g = nx.DiGraph()
    g.add_node("A", supply=10)
    g.add_node("B", supply=-10)
    g.add_edge("A", "B", capacity=15, cost=2)
    return g


class TestBasicMinCostFlow:
    def test_total_cost(self):
        result = solve_minimum_cost_flow(_build_mcf_graph())
        assert result["total_cost"] == 20  # 10 * 2

    def test_flow_edges(self):
        result = solve_minimum_cost_flow(_build_mcf_graph())
        assert len(result["flow_edges"]) == 1
        fe = result["flow_edges"][0]
        assert fe["source"] == "A"
        assert fe["target"] == "B"
        assert fe["flow"] == 10
        assert fe["capacity"] == 15
        assert fe["cost"] == 2
        assert fe["arc_total_cost"] == 20

    def test_flow_edge_pairs(self):
        result = solve_minimum_cost_flow(_build_mcf_graph())
        assert result["flow_edge_pairs"] == [("A", "B")]

    def test_flow_dict(self):
        result = solve_minimum_cost_flow(_build_mcf_graph())
        assert result["flow_dict"]["A"]["B"] == 10


class TestMultiPath:
    def test_cheapest_route(self):
        g = nx.DiGraph()
        g.add_node("S", supply=10)
        g.add_node("A", supply=0)
        g.add_node("T", supply=-10)
        g.add_edge("S", "A", capacity=10, cost=1)
        g.add_edge("A", "T", capacity=10, cost=1)
        g.add_edge("S", "T", capacity=10, cost=5)
        result = solve_minimum_cost_flow(g)
        assert result["total_cost"] == 20  # route via A: 10*(1+1) = 20


class TestTransshipment:
    def test_transshipment_node(self):
        g = nx.DiGraph()
        g.add_node("A", supply=5)
        g.add_node("B", supply=5)
        g.add_node("C", supply=0)
        g.add_node("D", supply=-10)
        g.add_edge("A", "C", capacity=10, cost=1)
        g.add_edge("B", "C", capacity=10, cost=2)
        g.add_edge("C", "D", capacity=10, cost=1)
        result = solve_minimum_cost_flow(g)
        assert result["total_cost"] == 5 * (1 + 1) + 5 * (2 + 1)  # 25


class TestInfeasible:
    def test_infeasible_raises(self):
        g = nx.DiGraph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-10)
        g.add_edge("A", "B", capacity=5, cost=1)
        with pytest.raises(AlgorithmExecutionError, match="no es factible"):
            solve_minimum_cost_flow(g)
