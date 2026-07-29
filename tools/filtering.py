import pandas as pd

def filter_data(df, col, operator, value):
    """return te filtered dataset"""
    if  pd.api.types.is_numeric_dtype(df[col]):
        value = float(value)

    if operator == ">":
        return df[df[col] > value]

    elif operator == "<":
        return df[df[col] < value]

    elif operator == "=":
        return df[df[col] == value]
    
    elif operator == "!=":
        return df[df[col] != value]