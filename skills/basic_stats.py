
from tools.stats import get_numeric_statistics


def analyze_basic_statistics(df,col):
    """Analyze the basic statistics of a numeric column"""

    stats=get_numeric_statistics(df,col)

    return {"analysis_type": "basic_statistics" , 
            "result": stats}