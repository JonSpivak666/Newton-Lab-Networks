import pandas as pd

from core.exceptions import FileImportError


def load_edges_from_csv(file):
    try:
        df = pd.read_csv(file)
    except pd.errors.EmptyDataError as error:
        raise FileImportError("El archivo CSV de arcos está vacío.") from error
    except pd.errors.ParserError as error:
        raise FileImportError(
            f"Error al leer el archivo CSV de arcos: {error}"
        ) from error
    except Exception as error:
        raise FileImportError(
            f"No se pudo importar el archivo CSV de arcos: {error}"
        ) from error
    if df.empty:
        raise FileImportError("El archivo CSV de arcos no contiene datos.")
    return df


def load_nodes_from_csv(file):
    try:
        df = pd.read_csv(file)
    except pd.errors.EmptyDataError as error:
        raise FileImportError("El archivo CSV de nodos está vacío.") from error
    except pd.errors.ParserError as error:
        raise FileImportError(
            f"Error al leer el archivo CSV de nodos: {error}"
        ) from error
    except Exception as error:
        raise FileImportError(
            f"No se pudo importar el archivo CSV de nodos: {error}"
        ) from error
    if df.empty:
        raise FileImportError("El archivo CSV de nodos no contiene datos.")
    return df


def load_edges_from_excel(file, sheet_name=0):
    try:
        df = pd.read_excel(file, sheet_name=sheet_name)
    except ValueError as error:
        raise FileImportError(
            f"Hoja no encontrada en el archivo Excel de arcos: {error}"
        ) from error
    except Exception as error:
        raise FileImportError(
            f"No se pudo importar el archivo Excel de arcos: {error}"
        ) from error
    if df.empty:
        raise FileImportError("El archivo Excel de arcos no contiene datos.")
    return df


def load_nodes_from_excel(file, sheet_name=0):
    try:
        df = pd.read_excel(file, sheet_name=sheet_name)
    except ValueError as error:
        raise FileImportError(
            f"Hoja no encontrada en el archivo Excel de nodos: {error}"
        ) from error
    except Exception as error:
        raise FileImportError(
            f"No se pudo importar el archivo Excel de nodos: {error}"
        ) from error
    if df.empty:
        raise FileImportError("El archivo Excel de nodos no contiene datos.")
    return df