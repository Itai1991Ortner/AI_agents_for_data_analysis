from tools.aggregation import group_and_aggregate

def analyze_grouped_data(
    df,
    group_column,
    value_column,
    metric,
    sort_order=None,
    limit=None
):
    """
    Analyze data by grouping rows and applying an aggregation.

    Parameters:
        df: pandas DataFrame
        group_column: column used to group the data
        value_column: column used for the calculation
        metric: aggregation type such as sum, mean or count
        sort_order: optional sorting direction
        limit: optional number of rows to return
    """

    result = group_and_aggregate(df, group_column,value_column,metric)


    return {"analysis_type": "group_aggregate","result": result}