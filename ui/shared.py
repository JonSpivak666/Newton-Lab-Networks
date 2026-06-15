"""Shared UI utilities to eliminate duplication across page modules."""

from typing import Callable

import pandas as pd
import streamlit as st

from core.exceptions import AlgorithmExecutionError, GraphValidationError
from services.export_service import dataframe_to_csv_bytes, dataframe_to_excel_bytes
from services.import_service import load_edges_from_csv, load_edges_from_excel


def load_file_or_default(
    uploaded_file,
    default_factory: Callable[[], pd.DataFrame],
    csv_loader: Callable = load_edges_from_csv,
    excel_loader: Callable = load_edges_from_excel,
    unsupported_msg: str = "Formato no soportado. Usa CSV o XLSX.",
) -> pd.DataFrame:
    """Load a DataFrame from an uploaded file, falling back to a default."""
    if uploaded_file is None:
        return default_factory()

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        return csv_loader(uploaded_file)

    if file_name.endswith(".xlsx"):
        return excel_loader(uploaded_file)

    st.warning(unsupported_msg)
    return default_factory()


def render_download_buttons(
    df: pd.DataFrame,
    *,
    csv_filename: str,
    excel_filename: str,
    sheet_name: str = "results",
    csv_label: str = "Descargar resultado CSV",
    excel_label: str = "Descargar resultado Excel",
) -> None:
    """Render a pair of CSV/Excel download buttons for a DataFrame."""
    csv_data = dataframe_to_csv_bytes(df)
    excel_data = dataframe_to_excel_bytes(df, sheet_name=sheet_name)

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            label=csv_label,
            data=csv_data,
            file_name=csv_filename,
            mime="text/csv",
        )

    with col2:
        st.download_button(
            label=excel_label,
            data=excel_data,
            file_name=excel_filename,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )


def handle_page_errors(func: Callable) -> Callable:
    """Decorator that wraps a page section with standard error handling."""

    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except GraphValidationError as error:
            st.error(f"Error de validación: {error}")
        except AlgorithmExecutionError as error:
            st.error(f"Error al ejecutar el algoritmo: {error}")
        except Exception as error:
            st.error(f"Error inesperado: {error}")

    return wrapper
