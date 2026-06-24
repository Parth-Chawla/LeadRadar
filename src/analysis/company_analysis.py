import pandas as pd


class CompanyAnalysis:
    """
    Performs company-related analysis.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def analyze(self):

        print("\nAnalyzing Companies...")

        reports = {}

        # --------------------------------------------------
        # Top Companies by Number of Jobs
        # --------------------------------------------------

        if "name" in self.df.columns:

            top_companies = (
                self.df["name"]
                .value_counts()
                .reset_index()
            )

            top_companies.columns = [
                "company_name",
                "job_count"
            ]

            reports["top_companies"] = top_companies

        # --------------------------------------------------
        # Company Size Distribution
        # --------------------------------------------------

        if "company_size" in self.df.columns:

            company_size = (
                self.df["company_size"]
                .value_counts()
                .reset_index()
            )

            company_size.columns = [
                "company_size",
                "count"
            ]

            reports["company_size"] = company_size

        # --------------------------------------------------
        # Company Popularity Distribution
        # --------------------------------------------------

        if "company_popularity" in self.df.columns:

            popularity = (
                self.df["company_popularity"]
                .value_counts()
                .reset_index()
            )

            popularity.columns = [
                "company_popularity",
                "count"
            ]

            reports["company_popularity"] = popularity

        print("Company Analysis Completed.")

        return reports