import streamlit as st

from config.settings import SUPPORTED_PROBLEMS


def render_sidebar():
    st.sidebar.title("Newton Lab Networks")

    selected_problem = st.sidebar.radio(
        "Selecciona el módulo",
        options=list(SUPPORTED_PROBLEMS.keys()),
        format_func=lambda key: SUPPORTED_PROBLEMS[key],
    )

    st.sidebar.markdown("---")

    st.sidebar.info(
        "Aplicación modular para resolver problemas clásicos de optimización en redes."
    )

    return selected_problem