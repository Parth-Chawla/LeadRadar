class ExperienceInsights:
    """
    Experience-related business insights.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def generate(self):

        print("\nGenerating Experience Insights...")

        reports = {}

        if "experience_category" in self.df.columns:

            reports["experience_distribution"] = (
                self.df["experience_category"]
                .value_counts()
                .reset_index()
            )

            reports["experience_distribution"].columns = [
                "experience_category",
                "job_count"
            ]

        if (
            "experience_category" in self.df.columns and
            "avg_salary" in self.df.columns
        ):

            reports["experience_salary"] = (
                self.df.groupby("experience_category")["avg_salary"]
                .mean()
                .round(2)
                .reset_index()
            )

        print("Experience Insights Generated.")

        return reports