import pandas as pd


class MissingValueAnalysis:
    """
    Generates missing value statistics for the dataset.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def analyze(self):

        print("\nAnalyzing Missing Values...")

        missing = self.df.isnull().sum()

        missing_percent = (
            self.df.isnull().sum() / len(self.df)
        ) * 100

        report = pd.DataFrame({
            "column": self.df.columns,
            "missing_values": missing.values,
            "missing_percentage": missing_percent.round(2).values
        })

        report = report.sort_values(
            by="missing_percentage",
            ascending=False
        )

        print("Missing Value Analysis Completed.")

        return report