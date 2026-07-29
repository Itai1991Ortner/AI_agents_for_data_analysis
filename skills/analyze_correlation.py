from tools.correlation import calculate_correlation


def analyze_correlation(df, column1, column2):

    result = calculate_correlation(df, column1, column2)

    return {
        "analysis_type": "correlation",
        "result": result
    }