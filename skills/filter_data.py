from tools.filtering import filter_data

def analyze_filtered_data(df, column, operator, value):

    result = filter_data(df, column, operator, value)

    return {
        "analysis_type": "filter",
        "result": result
    }