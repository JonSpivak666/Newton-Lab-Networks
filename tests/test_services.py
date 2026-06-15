import io
import pytest
import pandas as pd
import networkx as nx

from core.exceptions import GraphValidationError, AlgorithmExecutionError
from services.graph_service import create_graph_from_dataframes
from services.import_service import load_edges_from_csv, load_nodes_from_csv
from services.export_service import dataframe_to_csv_bytes, dataframe_to_excel_bytes
from services.optimization_service import (
    run_shortest_path,
    run_minimum_spanning_tree,
    run_maximum_flow,
    run_minimum_cost_flow,
)


# ---------------------------------------------------------------------------
# graph_service
# ---------------------------------------------------------------------------

class TestCreateGraphFromDataframes:
    def test_directed_graph(self):
        edges = pd.DataFrame(
            {"source": ["A", "B"], "target": ["B", "C"], "weight": [1, 2]}
        )
        g = create_graph_from_dataframes(edges, directed=True)
        assert g.is_directed()
        assert set(g.nodes()) == {"A", "B", "C"}

    def test_undirected_graph(self):
        edges = pd.DataFrame(
            {"source": ["A", "B"], "target": ["B", "C"], "weight": [1, 2]}
        )
        g = create_graph_from_dataframes(edges, directed=False)
        assert not g.is_directed()

    def test_with_nodes(self):
        edges = pd.DataFrame({"source": ["A"], "target": ["B"], "weight": [1]})
        nodes = pd.DataFrame({"node": ["A", "B"], "supply": [10, -10]})
        g = create_graph_from_dataframes(edges, nodes=nodes)
        assert g.nodes["A"]["supply"] == 10.0

    def test_invalid_edges_raises(self):
        edges = pd.DataFrame({"bad_col": ["A"]})
        with pytest.raises(GraphValidationError):
            create_graph_from_dataframes(edges)


# ---------------------------------------------------------------------------
# import_service
# ---------------------------------------------------------------------------

class TestImportService:
    def test_load_edges_from_csv(self):
        csv_content = "source,target,weight\nA,B,1\nB,C,2\n"
        df = load_edges_from_csv(io.StringIO(csv_content))
        assert len(df) == 2
        assert list(df.columns) == ["source", "target", "weight"]

    def test_load_nodes_from_csv(self):
        csv_content = "node,supply\nA,10\nB,-10\n"
        df = load_nodes_from_csv(io.StringIO(csv_content))
        assert len(df) == 2
        assert list(df.columns) == ["node", "supply"]


# ---------------------------------------------------------------------------
# export_service
# ---------------------------------------------------------------------------

class TestExportService:
    def test_csv_bytes(self):
        df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
        raw = dataframe_to_csv_bytes(df)
        assert isinstance(raw, bytes)
        text = raw.decode("utf-8")
        assert "a,b" in text
        assert "1,3" in text

    def test_excel_bytes(self):
        df = pd.DataFrame({"x": [10]})
        raw = dataframe_to_excel_bytes(df, sheet_name="test")
        assert isinstance(raw, bytes)
        assert len(raw) > 0

    def test_excel_custom_sheet_name(self):
        df = pd.DataFrame({"x": [1]})
        raw = dataframe_to_excel_bytes(df, sheet_name="my_sheet")
        result = pd.read_excel(io.BytesIO(raw), sheet_name="my_sheet")
        assert len(result) == 1


# ---------------------------------------------------------------------------
# optimization_service
# ---------------------------------------------------------------------------

def _sp_graph():
    g = nx.DiGraph()
    g.add_edge("A", "B", weight=1)
    g.add_edge("B", "C", weight=2)
    return g


def _mst_graph():
    g = nx.Graph()
    g.add_edge("A", "B", weight=1)
    g.add_edge("B", "C", weight=2)
    g.add_edge("A", "C", weight=5)
    return g


def _flow_graph():
    g = nx.DiGraph()
    g.add_edge("S", "T", capacity=10)
    return g


def _mcf_graph():
    g = nx.DiGraph()
    g.add_node("A", supply=5)
    g.add_node("B", supply=-5)
    g.add_edge("A", "B", capacity=10, cost=3)
    return g


class TestRunShortestPath:
    def test_runs(self):
        result = run_shortest_path(_sp_graph(), "A", "C", "dijkstra")
        assert result["distance"] == 3

    def test_validation_failure(self):
        with pytest.raises(GraphValidationError):
            run_shortest_path(_sp_graph(), "X", "C", "dijkstra")


class TestRunMST:
    def test_runs(self):
        result = run_minimum_spanning_tree(_mst_graph(), "kruskal")
        assert result["total_weight"] == 3

    def test_validation_failure(self):
        g = nx.DiGraph()
        g.add_edge("A", "B")
        with pytest.raises(GraphValidationError):
            run_minimum_spanning_tree(g, "kruskal")


class TestRunMaxFlow:
    def test_runs(self):
        result = run_maximum_flow(_flow_graph(), "S", "T", "edmonds_karp")
        assert result["flow_value"] == 10

    def test_validation_failure(self):
        with pytest.raises(GraphValidationError):
            run_maximum_flow(_flow_graph(), "X", "T", "edmonds_karp")


class TestRunMinCostFlow:
    def test_runs(self):
        result = run_minimum_cost_flow(_mcf_graph())
        assert result["total_cost"] == 15

    def test_validation_failure(self):
        g = nx.DiGraph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-5)  # unbalanced
        g.add_edge("A", "B", capacity=10)
        with pytest.raises(GraphValidationError):
            run_minimum_cost_flow(g)
