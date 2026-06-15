import math

import pandas as pd

from config.constants import (
    MAX_EDGE_CAPACITY,
    MAX_EDGE_COST,
    MAX_EDGE_WEIGHT,
    MAX_NODE_NAME_LENGTH,
    MAX_NODE_SUPPLY,
    MAX_ROWS,
)
from core.exceptions import GraphValidationError


def _validate_numeric_column(df: pd.DataFrame, column: str, max_abs: float):
    if column not in df.columns:
        return

    values = pd.to_numeric(df[column], errors="coerce")

    if values.isna().any():
        non_numeric = df[column][values.isna()].head(3).tolist()
        raise GraphValidationError(
            f"La columna '{column}' contiene valores no numéricos: {non_numeric}"
        )

    if (values.abs() > max_abs).any():
        raise GraphValidationError(
            f"La columna '{column}' contiene valores fuera del rango permitido "
            f"(máximo ±{max_abs:.0e})."
        )

    inf_mask = values.apply(lambda v: math.isinf(v) if isinstance(v, float) else False)
    if inf_mask.any():
        raise GraphValidationError(
            f"La columna '{column}' contiene valores infinitos."
        )


def _validate_node_names(df: pd.DataFrame, columns: list[str]):
    for col in columns:
        if col not in df.columns:
            continue

        str_vals = df[col].astype(str)

        too_long = str_vals[str_vals.str.len() > MAX_NODE_NAME_LENGTH]
        if not too_long.empty:
            raise GraphValidationError(
                f"Los nombres de nodo en '{col}' exceden el máximo de "
                f"{MAX_NODE_NAME_LENGTH} caracteres."
            )


def validate_edges_dataframe(edges: pd.DataFrame):
    required_columns = {"source", "target"}

    missing = required_columns.difference(edges.columns)

    if missing:
        raise GraphValidationError(
            f"Faltan columnas obligatorias en la tabla de arcos: {missing}"
        )

    if edges.empty:
        raise GraphValidationError("La tabla de arcos no puede estar vacía.")

    if len(edges) > MAX_ROWS:
        raise GraphValidationError(
            f"La tabla de arcos contiene {len(edges)} filas, "
            f"el máximo permitido es {MAX_ROWS}."
        )

    if edges["source"].isnull().any() or edges["target"].isnull().any():
        raise GraphValidationError("Existen arcos con nodos origen o destino vacíos.")

    _validate_node_names(edges, ["source", "target"])
    _validate_numeric_column(edges, "weight", MAX_EDGE_WEIGHT)
    _validate_numeric_column(edges, "capacity", MAX_EDGE_CAPACITY)
    _validate_numeric_column(edges, "cost", MAX_EDGE_COST)


def validate_nodes_dataframe(nodes: pd.DataFrame):
    if "node" not in nodes.columns:
        raise GraphValidationError(
            "Falta la columna obligatoria 'node' en la tabla de nodos."
        )

    if len(nodes) > MAX_ROWS:
        raise GraphValidationError(
            f"La tabla de nodos contiene {len(nodes)} filas, "
            f"el máximo permitido es {MAX_ROWS}."
        )

    _validate_node_names(nodes, ["node"])
    _validate_numeric_column(nodes, "supply", MAX_NODE_SUPPLY)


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
