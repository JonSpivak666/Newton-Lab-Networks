import pytest
import pandas as pd

from core.data_structures import OptimizationResult
from core.exceptions import GraphValidationError, AlgorithmExecutionError
from core.graph_model import GraphInputData, GraphModel
from core.validators import (
    validate_edges_dataframe,
    validate_shortest_path_inputs,
    validate_mst_inputs,
    validate_max_flow_inputs,
    validate_min_cost_flow_inputs,
)


# ---------------------------------------------------------------------------
# data_structures
# ---------------------------------------------------------------------------

class TestOptimizationResult:
    def test_creation(self):
        result = OptimizationResult(
            problem_type="shortest_path",
            objective_value=10,
            solution_edges=[("A", "B"), ("B", "C")],
            metadata={"method": "dijkstra"},
        )
        assert result.problem_type == "shortest_path"
        assert result.objective_value == 10
        assert result.solution_edges == [("A", "B"), ("B", "C")]
        assert result.metadata == {"method": "dijkstra"}

    def test_equality(self):
        r1 = OptimizationResult("sp", 5, [("A", "B")], {})
        r2 = OptimizationResult("sp", 5, [("A", "B")], {})
        assert r1 == r2

    def test_int_and_float_objective(self):
        r_int = OptimizationResult("mst", 7, [], {})
        r_float = OptimizationResult("mst", 7.5, [], {})
        assert isinstance(r_int.objective_value, int)
        assert isinstance(r_float.objective_value, float)


# ---------------------------------------------------------------------------
# exceptions
# ---------------------------------------------------------------------------

class TestExceptions:
    def test_graph_validation_error(self):
        with pytest.raises(GraphValidationError, match="test"):
            raise GraphValidationError("test")

    def test_algorithm_execution_error(self):
        with pytest.raises(AlgorithmExecutionError, match="algo"):
            raise AlgorithmExecutionError("algo")

    def test_inheritance(self):
        assert issubclass(GraphValidationError, Exception)
        assert issubclass(AlgorithmExecutionError, Exception)


# ---------------------------------------------------------------------------
# graph_model
# ---------------------------------------------------------------------------

def _simple_edges():
    return pd.DataFrame(
        {"source": ["A", "B", "C"], "target": ["B", "C", "D"], "weight": [1, 2, 3]}
    )


class TestGraphInputData:
    def test_defaults(self):
        data = GraphInputData(edges=_simple_edges())
        assert data.nodes is None
        assert data.directed is True

    def test_undirected(self):
        data = GraphInputData(edges=_simple_edges(), directed=False)
        assert data.directed is False


class TestGraphModel:
    def test_build_directed(self):
        data = GraphInputData(edges=_simple_edges(), directed=True)
        model = GraphModel(data)
        g = model.get_graph()
        assert g.is_directed()
        assert set(g.nodes()) == {"A", "B", "C", "D"}
        assert g["A"]["B"]["weight"] == 1.0

    def test_build_undirected(self):
        data = GraphInputData(edges=_simple_edges(), directed=False)
        model = GraphModel(data)
        g = model.get_graph()
        assert not g.is_directed()
        assert set(g.nodes()) == {"A", "B", "C", "D"}

    def test_with_nodes_and_supply(self):
        edges = pd.DataFrame(
            {"source": ["A", "B"], "target": ["B", "C"], "weight": [1, 2]}
        )
        nodes = pd.DataFrame({"node": ["A", "B", "C"], "supply": [10, 0, -10]})
        data = GraphInputData(edges=edges, nodes=nodes, directed=True)
        model = GraphModel(data)
        g = model.get_graph()
        assert g.nodes["A"]["supply"] == 10.0
        assert g.nodes["C"]["supply"] == -10.0

    def test_default_attributes(self):
        edges = pd.DataFrame({"source": ["A"], "target": ["B"]})
        data = GraphInputData(edges=edges, directed=True)
        model = GraphModel(data)
        g = model.get_graph()
        assert g["A"]["B"]["weight"] == 1.0
        assert g["A"]["B"]["capacity"] == 0.0
        assert g["A"]["B"]["cost"] == 0.0

    def test_nodes_method(self):
        data = GraphInputData(edges=_simple_edges())
        model = GraphModel(data)
        assert set(model.nodes()) == {"A", "B", "C", "D"}

    def test_edges_method(self):
        data = GraphInputData(edges=_simple_edges())
        model = GraphModel(data)
        edges = model.edges()
        assert len(edges) == 3
        assert all(len(e) == 3 for e in edges)  # (u, v, data)

    def test_empty_nodes_dataframe_ignored(self):
        edges = pd.DataFrame({"source": ["A"], "target": ["B"], "weight": [1]})
        nodes = pd.DataFrame(columns=["node", "supply"])
        data = GraphInputData(edges=edges, nodes=nodes, directed=True)
        model = GraphModel(data)
        g = model.get_graph()
        assert "A" in g.nodes()


# ---------------------------------------------------------------------------
# validators
# ---------------------------------------------------------------------------

class TestValidateEdgesDataframe:
    def test_valid(self):
        df = _simple_edges()
        validate_edges_dataframe(df)  # should not raise

    def test_missing_source_column(self):
        df = pd.DataFrame({"target": ["B"], "weight": [1]})
        with pytest.raises(GraphValidationError, match="columnas obligatorias"):
            validate_edges_dataframe(df)

    def test_missing_target_column(self):
        df = pd.DataFrame({"source": ["A"], "weight": [1]})
        with pytest.raises(GraphValidationError, match="columnas obligatorias"):
            validate_edges_dataframe(df)

    def test_empty_dataframe(self):
        df = pd.DataFrame({"source": [], "target": []})
        with pytest.raises(GraphValidationError, match="vacía"):
            validate_edges_dataframe(df)

    def test_null_source(self):
        df = pd.DataFrame({"source": [None, "A"], "target": ["B", "C"]})
        with pytest.raises(GraphValidationError, match="vacíos"):
            validate_edges_dataframe(df)

    def test_null_target(self):
        df = pd.DataFrame({"source": ["A", "B"], "target": ["B", None]})
        with pytest.raises(GraphValidationError, match="vacíos"):
            validate_edges_dataframe(df)


class TestValidateShortestPathInputs:
    def _graph(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_edge("A", "B", weight=1)
        return g

    def test_valid(self):
        validate_shortest_path_inputs(self._graph(), "A", "B")

    def test_invalid_source(self):
        with pytest.raises(GraphValidationError, match="origen"):
            validate_shortest_path_inputs(self._graph(), "X", "B")

    def test_invalid_target(self):
        with pytest.raises(GraphValidationError, match="destino"):
            validate_shortest_path_inputs(self._graph(), "A", "X")


class TestValidateMstInputs:
    def test_undirected_ok(self):
        import networkx as nx
        g = nx.Graph()
        g.add_edge("A", "B")
        validate_mst_inputs(g)

    def test_directed_fails(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_edge("A", "B")
        with pytest.raises(GraphValidationError, match="no dirigida"):
            validate_mst_inputs(g)


class TestValidateMaxFlowInputs:
    def _directed_graph(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_edge("S", "T", capacity=10)
        return g

    def test_valid(self):
        validate_max_flow_inputs(self._directed_graph(), "S", "T")

    def test_undirected_fails(self):
        import networkx as nx
        g = nx.Graph()
        g.add_edge("S", "T", capacity=10)
        with pytest.raises(GraphValidationError, match="dirigida"):
            validate_max_flow_inputs(g, "S", "T")

    def test_missing_source(self):
        with pytest.raises(GraphValidationError, match="fuente"):
            validate_max_flow_inputs(self._directed_graph(), "X", "T")

    def test_missing_sink(self):
        with pytest.raises(GraphValidationError, match="sumidero"):
            validate_max_flow_inputs(self._directed_graph(), "S", "X")

    def test_zero_capacity(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_edge("S", "T", capacity=0)
        with pytest.raises(GraphValidationError, match="capacidad positiva"):
            validate_max_flow_inputs(g, "S", "T")


class TestValidateMinCostFlowInputs:
    def _balanced_graph(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-10)
        g.add_edge("A", "B", capacity=15, cost=2)
        return g

    def test_valid(self):
        validate_min_cost_flow_inputs(self._balanced_graph())

    def test_undirected_fails(self):
        import networkx as nx
        g = nx.Graph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-10)
        g.add_edge("A", "B", capacity=15)
        with pytest.raises(GraphValidationError, match="dirigida"):
            validate_min_cost_flow_inputs(g)

    def test_unbalanced_supply(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-5)
        g.add_edge("A", "B", capacity=15)
        with pytest.raises(GraphValidationError, match="igual a cero"):
            validate_min_cost_flow_inputs(g)

    def test_zero_capacity(self):
        import networkx as nx
        g = nx.DiGraph()
        g.add_node("A", supply=10)
        g.add_node("B", supply=-10)
        g.add_edge("A", "B", capacity=0)
        with pytest.raises(GraphValidationError, match="capacidad positiva"):
            validate_min_cost_flow_inputs(g)
