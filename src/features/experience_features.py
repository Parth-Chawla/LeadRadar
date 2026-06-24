import pandas as pd


class ExperienceFeatures:
    """
    Creates experience-related engineered features.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def create_features(self):

        print("\nCreating Experience Features...")

        # Fill missing values
        self.df["formatted_experience_level"] = (
            self.df["formatted_experience_level"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        # Normalize text
        self.df["experience_level"] = (
            self.df["formatted_experience_level"]
            .str.lower()
        )

        # Experience Category
        self.df["experience_category"] = "Other"

        self.df.loc[
            self.df["experience_level"].str.contains(
                "intern", case=False, na=False
            ),
            "experience_category"
        ] = "Internship"

        self.df.loc[
            self.df["experience_level"].str.contains(
                "entry|associate|junior", case=False, na=False
            ),
            "experience_category"
        ] = "Entry"

        self.df.loc[
            self.df["experience_level"].str.contains(
                "mid|intermediate", case=False, na=False
            ),
            "experience_category"
        ] = "Mid"

        self.df.loc[
            self.df["experience_level"].str.contains(
                "senior|lead|principal|staff", case=False, na=False
            ),
            "experience_category"
        ] = "Senior"

        self.df.loc[
            self.df["experience_level"].str.contains(
                "director|executive|vp|chief|manager", case=False, na=False
            ),
            "experience_category"
        ] = "Management"

        # Experience Available Flag
        self.df["experience_available"] = (
            self.df["formatted_experience_level"] != "Unknown"
        ).astype(int)

        print("Experience Features Added Successfully.")

        return self.df