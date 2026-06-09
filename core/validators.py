import pandas as pd

from core.exceptions import GraphValidationError


def validate_edges_dataframe(edges: pd.DataFrame):
    required_columns = {"source", "target"}

    missing = required_columns.difference(edges.columns)

    if missing:
        raise GraphValidationError(
            f"Faltan columnas obligatorias en la tabla de arcos: {missing}"
        )

    if edges.empty:
        raise GraphValidationError("La tabla de arcos no puede estar vacía.")

    if edges["source"].isnull().any() or edges["target"].isnull().any():
        raise GraphValidationError("Existen arcos con nodos origen o destino vacíos.")


def validate_shortest_path_inputs(graph, source, target):
    if source not in graph.nodes:
        raise GraphValidationError(f"El nodo origen '{source}' no existe en la red.")

    if target not in graph.nodes:
        raise GraphValidationError(f"El nodo destino '{target}' no existe en la red.")


def validate_mst_inputs(graph):
    if graph.is_directed():
        raise GraphValidationError(
            "El árbol de expansión mínima requiere una red no dirigida."
        )


def validate_max_flow_inputs(graph, source, sink):
    if not graph.is_directed():
        raise GraphValidationError("El flujo máximo requiere una red dirigida.")

    if source not in graph.nodes:
        raise GraphValidationError(f"El nodo fuente '{source}' no existe en la red.")

    if sink not in graph.nodes:
        raise GraphValidationError(f"El nodo sumidero '{sink}' no existe en la red.")

    for u, v, data in graph.edges(data=True):
        if data.get("capacity", 0) <= 0:
            raise GraphValidationError(
                f"El arco ({u}, {v}) debe tener capacidad positiva."
            )


def validate_min_cost_flow_inputs(graph):
    if not graph.is_directed():
        raise GraphValidationError("El flujo a costo mínimo requiere una red dirigida.")

    total_supply = sum(data.get("supply", 0) for _, data in graph.nodes(data=True))

    if abs(total_supply) > 1e-9:
        raise GraphValidationError(
            "La suma de ofertas y demandas debe ser igual a cero."
        )

    for u, v, data in graph.edges(data=True):
        if data.get("capacity", 0) <= 0:
            raise GraphValidationError(
                f"El arco ({u}, {v}) debe tener capacidad positiva."
            )