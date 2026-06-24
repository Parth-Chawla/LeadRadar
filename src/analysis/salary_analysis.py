import pandas as pd


class SalaryAnalysis:
    """
    Performs salary analysis on the feature engineered dataset.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def analyze(self):

        print("\nAnalyzing Salaries...")

        salary_columns = [
            "min_salary",
            "max_salary",
            "med_salary",
            "avg_salary"
        ]

        report = []

        for column in salary_columns:

            if column not in self.df.columns:
                continue

            report.append({
                "column": column,
                "count": self.df[column].count(),
                "mean": round(self.df[column].mean(), 2),
                "median": round(self.df[column].median(), 2),
                "minimum": round(self.df[column].min(), 2),
                "maximum": round(self.df[column].max(), 2),
                "std": round(self.df[column].std(), 2)
            })

        report = pd.DataFrame(report)

        print("Salary Analysis Completed.")

        return report