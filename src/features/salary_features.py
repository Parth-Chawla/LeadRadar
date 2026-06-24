import numpy as np


class SalaryFeatures:
    """
    Creates salary-related engineered features.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def create_features(self):

        print("\nCreating Salary Features...")

        # Fill missing salaries with 0 for calculations
        self.df["min_salary"] = self.df["min_salary"].fillna(0)
        self.df["max_salary"] = self.df["max_salary"].fillna(0)
        self.df["med_salary"] = self.df["med_salary"].fillna(0)

        # Average salary
        self.df["avg_salary"] = (
            self.df["min_salary"] +
            self.df["max_salary"]
        ) / 2

        # If average is zero but median exists, use median
        self.df.loc[
            (self.df["avg_salary"] == 0) &
            (self.df["med_salary"] > 0),
            "avg_salary"
        ] = self.df["med_salary"]

        # Salary available
        self.df["salary_available"] = (
            self.df["avg_salary"] > 0
        ).astype(int)

        # Salary range
        self.df["salary_range"] = (
            self.df["max_salary"] -
            self.df["min_salary"]
        )

        self.df["salary_range"] = (
            self.df["salary_range"]
            .clip(lower=0)
        )

        # Log salary (helps ML models)
        self.df["salary_log"] = np.log1p(
            self.df["avg_salary"]
        )

        # Salary buckets
        self.df["salary_bucket"] = "Unknown"

        self.df.loc[
            self.df["avg_salary"] < 50000,
            "salary_bucket"
        ] = "Low"

        self.df.loc[
            (self.df["avg_salary"] >= 50000) &
            (self.df["avg_salary"] < 100000),
            "salary_bucket"
        ] = "Medium"

        self.df.loc[
            (self.df["avg_salary"] >= 100000) &
            (self.df["avg_salary"] < 200000),
            "salary_bucket"
        ] = "High"

        self.df.loc[
            self.df["avg_salary"] >= 200000,
            "salary_bucket"
        ] = "Very High"

        print("Salary Features Added Successfully.")

        return self.df