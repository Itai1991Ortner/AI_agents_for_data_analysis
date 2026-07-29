

from tools.data_quality import check_nulls, inspect_dataset,check_duplicates

def analyze_data_quality(df):
    return {
        "inspection": inspect_dataset(df),
        "nulls": check_nulls(df),
        "duplicates": check_duplicates(df)
    }