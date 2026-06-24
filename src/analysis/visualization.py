from pathlib import Path
import matplotlib.pyplot as plt


class Visualization:
    """
    Generates charts for EDA reports.
    """

    def __init__(self):

        self.chart_folder = Path("reports/charts")
        self.chart_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def bar_chart(
        self,
        dataframe,
        x_column,
        y_column,
        title,
        filename,
        top_n=10
    ):

        dataframe = dataframe.head(top_n)

        plt.figure(figsize=(10, 6))

        plt.bar(
            dataframe[x_column],
            dataframe[y_column]
        )

        plt.xticks(rotation=45, ha="right")

        plt.title(title)

        plt.tight_layout()

        plt.savefig(
            self.chart_folder / filename
        )

        plt.close()

    def histogram(
        self,
        dataframe,
        column,
        title,
        filename
    ):

        plt.figure(figsize=(10, 6))

        dataframe[column].dropna().hist(
            bins=30
        )

        plt.title(title)

        plt.tight_layout()

        plt.savefig(
            self.chart_folder / filename
        )

        plt.close()