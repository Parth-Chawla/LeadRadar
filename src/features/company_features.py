import numpy as np


class CompanyFeatures:
    """
    Creates company-related engineered features.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def create_features(self):

        print("\nCreating Company Features...")

        # Fill missing values
        self.df["employee_count"] = self.df["employee_count"].fillna(0)
        self.df["follower_count"] = self.df["follower_count"].fillna(0)

        # --------------------------------------------------
        # Employee Size Category
        # --------------------------------------------------

        self.df["company_size"] = "Unknown"

        self.df.loc[
            self.df["employee_count"] < 50,
            "company_size"
        ] = "Startup"

        self.df.loc[
            (self.df["employee_count"] >= 50) &
            (self.df["employee_count"] < 250),
            "company_size"
        ] = "Small"

        self.df.loc[
            (self.df["employee_count"] >= 250) &
            (self.df["employee_count"] < 1000),
            "company_size"
        ] = "Medium"

        self.df.loc[
            (self.df["employee_count"] >= 1000) &
            (self.df["employee_count"] < 10000),
            "company_size"
        ] = "Large"

        self.df.loc[
            self.df["employee_count"] >= 10000,
            "company_size"
        ] = "Enterprise"

        # --------------------------------------------------
        # Followers Log
        # --------------------------------------------------

        self.df["followers_log"] = np.log1p(
            self.df["follower_count"]
        )

        # --------------------------------------------------
        # Company Popularity
        # --------------------------------------------------

        self.df["company_popularity"] = "Low"

        self.df.loc[
            self.df["follower_count"] >= 10000,
            "company_popularity"
        ] = "Medium"

        self.df.loc[
            self.df["follower_count"] >= 100000,
            "company_popularity"
        ] = "High"

        self.df.loc[
            self.df["follower_count"] >= 1000000,
            "company_popularity"
        ] = "Very High"

        # --------------------------------------------------
        # Company Age Available
        # --------------------------------------------------

        if "founded" in self.df.columns:

            self.df["company_age_available"] = (
                self.df["founded"].notna()
            ).astype(int)

        print("Company Features Added Successfully.")

        return self.df