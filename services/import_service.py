import pandas as pd

from config.constants import (
    MAX_ROWS,
    MAX_UPLOAD_SIZE_BYTES,
    MAX_UPLOAD_SIZE_MB,
)
from core.exceptions import GraphValidationError


def _check_file_size(file):
    file.seek(0, 2)
    size = file.tell()
    file.seek(0)

    if size > MAX_UPLOAD_SIZE_BYTES:
        raise GraphValidationError(
            f"El archivo excede el tamaño máximo permitido de {MAX_UPLOAD_SIZE_MB} MB."
        )


def _check_row_count(df: pd.DataFrame, label: str = "archivo"):
    if len(df) > MAX_ROWS:
        raise GraphValidationError(
            f"El {label} contiene {len(df)} filas, el máximo permitido es {MAX_ROWS}."
        )


def load_edges_from_csv(file):
    _check_file_size(file)
    df = pd.read_csv(file)
    _check_row_count(df, "archivo de arcos")
    return df


def load_nodes_from_csv(file):
    _check_file_size(file)
    df = pd.read_csv(file)
    _check_row_count(df, "archivo de nodos")
    return df


def load_edges_from_excel(file, sheet_name=0):
    _check_file_size(file)
    df = pd.read_excel(file, sheet_name=sheet_name)
    _check_row_count(df, "archivo de arcos")
    return df


def load_nodes_from_excel(file, sheet_name=0):
    _check_file_size(file)
    df = pd.read_excel(file, sheet_name=sheet_name)
    _check_row_count(df, "archivo de nodos")
    return df
