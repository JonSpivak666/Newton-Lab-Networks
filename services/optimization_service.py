from algorithms.shortest_path import solve_shortest_path
from algorithms.minimum_spanning_tree import solve_minimum_spanning_tree
from algorithms.maximum_flow import solve_maximum_flow
from algorithms.minimum_cost_flow import solve_minimum_cost_flow

from core.validators import (
    validate_shortest_path_inputs,
    validate_mst_inputs,
    validate_max_flow_inputs,
    validate_min_cost_flow_inputs,
)


def run_shortest_path(graph, source, target, method):
    validate_shortest_path_inputs(graph, source, target)

    return solve_shortest_path(
        graph=graph,
        source=source,
        target=target,
        method=method,
    )


def run_minimum_spanning_tree(graph, method):
    validate_mst_inputs(graph)

    return solve_minimum_spanning_tree(
        graph=graph,
        method=method,
    )


def run_maximum_flow(graph, source, sink, method):
    validate_max_flow_inputs(graph, source, sink)

    return solve_maximum_flow(
        graph=graph,
        source=source,
        sink=sink,
        method=method,
    )


def run_minimum_cost_flow(graph):
    validate_min_cost_flow_inputs(graph)

    return solve_minimum_cost_flow(graph)