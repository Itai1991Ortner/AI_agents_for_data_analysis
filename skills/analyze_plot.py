from tools.plotting import create_plot


def analyze_plot(df, column1, column2=None):

    result = create_plot(df, column1, column2)

    return {
        "analysis_type": "plot",
        "result": result
    }
