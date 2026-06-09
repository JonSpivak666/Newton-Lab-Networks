import pandas as pd


def load_edges_from_csv(file):
    return pd.read_csv(file)


def load_nodes_from_csv(file):
    return pd.read_csv(file)


def load_edges_from_excel(file, sheet_name=0):
    return pd.read_excel(file, sheet_name=sheet_name)


def load_nodes_from_excel(file, sheet_name=0):
    return pd.read_excel(file, sheet_name=sheet_name)