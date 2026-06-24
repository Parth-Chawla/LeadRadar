import pandas as pd


class LocationFeatures:
    """
    Creates location-related engineered features.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def create_features(self):

        print("\nCreating Location Features...")

        # Fill missing values
        self.df["location"] = self.df["location"].fillna("Unknown")
        self.df["city"] = self.df["city"].fillna("Unknown")
        self.df["state"] = self.df["state"].fillna("Unknown")
        self.df["country"] = self.df["country"].fillna("Unknown")

        # Clean whitespace
        self.df["location"] = self.df["location"].str.strip()
        self.df["city"] = self.df["city"].str.strip()
        self.df["state"] = self.df["state"].str.strip()
        self.df["country"] = self.df["country"].str.strip()

        # Remote flag
        self.df["is_remote"] = self.df["remote_allowed"].fillna(0).astype(int)

        # Location available
        self.df["location_available"] = (
            self.df["location"] != "Unknown"
        ).astype(int)

        # Full location
        self.df["full_location"] = (
            self.df["city"] + ", " +
            self.df["state"] + ", " +
            self.df["country"]
        )

        # USA flag
        self.df["is_usa"] = (
            self.df["country"]
            .str.lower()
            .str.contains("united states|usa", na=False)
        ).astype(int)

        print("Location Features Added Successfully.")

        return self.df