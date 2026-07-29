import pandas as pd

def group_and_aggregate(df,group_column,value_column,aggregation_metric):
    """retrives the aggregated version of the df as requested"""

    return df.groupby(group_column).agg(**{f"{aggregation_metric}_{value_column}":(value_column,aggregation_metric)}).reset_index()

    