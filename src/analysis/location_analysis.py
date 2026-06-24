import pandas as pd


class LocationAnalysis:
    """
    Performs location-related analysis.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def analyze(self):

        print("\nAnalyzing Locations...")

        reports = {}

        # --------------------------------------------------
        # Top Locations
        # --------------------------------------------------

        if "location" in self.df.columns:

            top_locations = (
                self.df["location"]
                .fillna("Unknown")
                .value_counts()
                .reset_index()
            )

            top_locations.columns = [
                "location",
                "job_count"
            ]

            reports["top_locations"] = top_locations

        # --------------------------------------------------
        # Top Countries
        # --------------------------------------------------

        if "country" in self.df.columns:

            top_countries = (
                self.df["country"]
                .fillna("Unknown")
                .value_counts()
                .reset_index()
            )

            top_countries.columns = [
                "country",
                "job_count"
            ]

            reports["top_countries"] = top_countries

        # --------------------------------------------------
        # Top States
        # --------------------------------------------------

        if "state" in self.df.columns:

            top_states = (
                self.df["state"]
                .fillna("Unknown")
                .value_counts()
                .reset_index()
            )

            top_states.columns = [
                "state",
                "job_count"
            ]

            reports["top_states"] = top_states

        # --------------------------------------------------
        # Remote Jobs
        # --------------------------------------------------

        if "is_remote" in self.df.columns:

            remote_jobs = (
                self.df["is_remote"]
                .value_counts()
                .reset_index()
            )

            remote_jobs.columns = [
                "is_remote",
                "count"
            ]

            reports["remote_jobs"] = remote_jobs

        print("Location Analysis Completed.")

        return reports