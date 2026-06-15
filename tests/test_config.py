from config.constants import DIRECTED_PROBLEMS, UNDIRECTED_PROBLEMS, EDGE_COLUMNS, NODE_COLUMNS
from config.settings import APP_NAME, SUPPORTED_PROBLEMS, DEFAULT_LAYOUT


class TestConstants:
    def test_directed_problems(self):
        assert "shortest_path" in DIRECTED_PROBLEMS
        assert "maximum_flow" in DIRECTED_PROBLEMS
        assert "minimum_cost_flow" in DIRECTED_PROBLEMS

    def test_undirected_problems(self):
        assert "minimum_spanning_tree" in UNDIRECTED_PROBLEMS

    def test_edge_columns(self):
        assert "source" in EDGE_COLUMNS
        assert "target" in EDGE_COLUMNS

    def test_node_columns(self):
        assert "node" in NODE_COLUMNS
        assert "supply" in NODE_COLUMNS


class TestSettings:
    def test_app_name(self):
        assert APP_NAME == "Newton Lab Networks"

    def test_supported_problems(self):
        assert len(SUPPORTED_PROBLEMS) == 4

    def test_default_layout(self):
        assert DEFAULT_LAYOUT == "spring"
