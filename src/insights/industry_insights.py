class IndustryInsights:
    """
    Industry-related insights.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def generate(self):

        print("\nGenerating Industry Insights...")

        reports = {}

        if "industry" in self.df.columns:

            reports["top_industries"] = (
                self.df["industry"]
                .value_counts()
                .head(20)
                .reset_index()
            )

            reports["top_industries"].columns = [
                "industry",
                "jobs"
            ]

        print("Industry Insights Generated.")

        return reports