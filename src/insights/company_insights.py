class CompanyInsights:
    """
    Company-related business insights.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def generate(self):

        print("\nGenerating Company Insights...")

        reports = {}

        # Top hiring companies
        if "name" in self.df.columns:

            reports["top_hiring_companies"] = (
                self.df["name"]
                .value_counts()
                .head(20)
                .reset_index()
            )

            reports["top_hiring_companies"].columns = [
                "company",
                "jobs_posted"
            ]

        # Company size distribution
        if "company_size" in self.df.columns:

            reports["company_size_distribution"] = (
                self.df["company_size"]
                .value_counts()
                .reset_index()
            )

            reports["company_size_distribution"].columns = [
                "company_size",
                "count"
            ]

        # Company popularity
        if "company_popularity" in self.df.columns:

            reports["company_popularity"] = (
                self.df["company_popularity"]
                .value_counts()
                .reset_index()
            )

            reports["company_popularity"].columns = [
                "popularity",
                "count"
            ]

        print("Company Insights Generated.")

        return reports