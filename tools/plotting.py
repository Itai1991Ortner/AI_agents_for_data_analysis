import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os


def create_plot(df, col1, col2=None):

    plt.figure()

    if col2 is None:
        if pd.api.types.is_numeric_dtype(df[col1]):
            plot_type = "histplot"
            sns.histplot(data=df, x=col1)
        else:
            plot_type = "countplot"
            sns.countplot(data=df,x=col1)
    else:
        is_numeric_1 = pd.api.types.is_numeric_dtype(df[col1])
        is_numeric_2 = pd.api.types.is_numeric_dtype(df[col2])

        if is_numeric_1 and is_numeric_2:
            plot_type = "scatterplot"
            sns.scatterplot(data=df, x=col1, y=col2)

        elif is_numeric_1 or is_numeric_2:
            if is_numeric_1:
                numeric_col, categorical_col = col1, col2
            else:
                numeric_col, categorical_col = col2, col1

            plot_type = "boxplot"
            sns.boxplot(data=df, x=categorical_col, y=numeric_col)

        else:
            raise ValueError("Cannot plot two categorical columns")

    title = f"{plot_type}: {col1}" + (f" vs {col2}" if col2 else "")
    plt.title(title)
    plt.xticks(rotation=45)

    os.makedirs("plots", exist_ok=True)
    path = "plots/last_plot.png"
    plt.savefig(path)
    plt.close()

    return {
        "plot_type": plot_type,
        "columns": [c for c in [col1, col2] if c is not None],
        "path": path
    }
