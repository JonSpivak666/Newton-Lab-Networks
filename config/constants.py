DIRECTED_PROBLEMS = {
    "shortest_path",
    "maximum_flow",
    "minimum_cost_flow",
}

UNDIRECTED_PROBLEMS = {
    "minimum_spanning_tree",
}

EDGE_COLUMNS = [
    "source",
    "target",
    "weight",
    "capacity",
    "cost",
]

NODE_COLUMNS = [
    "node",
    "supply",
]

MAX_UPLOAD_SIZE_MB = 10
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024

MAX_ROWS = 10_000
MAX_NODE_NAME_LENGTH = 100
MAX_EDGE_WEIGHT = 1e12
MAX_EDGE_CAPACITY = 1e12
MAX_EDGE_COST = 1e12
MAX_NODE_SUPPLY = 1e12