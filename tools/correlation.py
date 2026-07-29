import pandas as pd

def calculate_correlation(df, column1, column2):
    """takes to numerical columns and calculate their correlation"""

    correl= df[[column1, column2]].corr().loc[column1, column2]

    return {"column1":  column1,
             "column2": column2,
             "correlation": correl}
