import pandas as pd
from io import BytesIO

from core.exceptions import ExportError


def dataframe_to_csv_bytes(df: pd.DataFrame):
    try:
        return df.to_csv(index=False).encode("utf-8")
    except Exception as error:
        raise ExportError(
            f"Error al exportar los resultados a CSV: {error}"
        ) from error


def dataframe_to_excel_bytes(df: pd.DataFrame, sheet_name="results"):
    try:
        output = BytesIO()

        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name=sheet_name)

        return output.getvalue()
    except Exception as error:
        raise ExportError(
            f"Error al exportar los resultados a Excel: {error}"
        ) from error