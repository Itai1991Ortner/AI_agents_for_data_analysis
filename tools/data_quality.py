import pandas as pd
import matplotlib
import openai
from dotenv import load_dotenv

def inspect_dataset(df):
    """This method retrives the  info details of the df"""
    result = {}

    rows,columns=df.shape
    result["rows"] = rows
    result["columns"] = columns
    result["column_names"] = df.columns.tolist()
    result["data_types"] = df.dtypes.astype(str).to_dict()

    return result



def check_nulls(df):
    """This method calculate the amount of null values for each df feature"""

    return df.isnull().sum().astype(int).to_dict()


def check_duplicates(df):
    "check amount of fully dulicated rows in the dataset"
    return {"duplicate_rows" : df.duplicated().sum()}