import pandas as pd
import numpy as np

def get_numeric_statistics(df,col):
    """Return basic statistics for a numeric column"""
    if col not in df.columns:
        return {
            "error": f"Column '{col}' does not exist."
        }

    if not pd.api.types.is_numeric_dtype(df[col]):
        return {
            "error": f"Column '{col}' is not numeric."
        }

    return {
        "column": col,
        "count": int(df[col].count()),
        "mean": float(df[col].mean()),
        "median": float(df[col].median()),
        "std": float(df[col].std()),
        "min": float(df[col].min()),
        "max": float(df[col].max())
    }