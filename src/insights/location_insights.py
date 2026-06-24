class LocationInsights:
    """
    Location-related insights.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def generate(self):

        print("\nGenerating Location Insights...")

        reports = {}

        if "location" in self.df.columns:

            reports["top_locations"] = (
                self.df["location"]
                .value_counts()
                .head(20)
                .reset_index()
            )

            reports["top_locations"].columns = [
                "location",
                "jobs"
            ]

        if "is_remote" in self.df.columns:

            reports["remote_jobs"] = (
                self.df["is_remote"]
                .value_counts()
                .reset_index()
            )

            reports["remote_jobs"].columns = [
                "is_remote",
                "count"
            ]

        print("Location Insights Generated.")

        return reports