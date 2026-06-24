import pandas as pd


class SalaryInsights:

    """
    Salary-related business insights.
    """

    def __init__(self, dataframe):

        self.df = dataframe

    def generate(self):

        print("\nGenerating Salary Insights...")

        reports = {}

        if "avg_salary" in self.df.columns:

            reports["highest_paying_jobs"] = (

                self.df[
                    ["title", "name", "avg_salary"]
                ]

                .sort_values(
                    by="avg_salary",
                    ascending=False
                )

                .head(20)

            )

        if (
            "experience_category" in self.df.columns and
            "avg_salary" in self.df.columns
        ):

            reports["salary_by_experience"] = (

                self.df

                .groupby(
                    "experience_category"
                )["avg_salary"]

                .mean()

                .round(2)

                .reset_index()

            )

        print("Salary Insights Generated.")

        return reports