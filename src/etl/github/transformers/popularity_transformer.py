class PopularityTransformer:
    """
    Creates popularity features.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def transform(self):

        print("\nCreating Popularity Features...")

        df = self.datasets["repository_master"].copy()

        for col in [
            "stars",
            "forks",
            "watchers"
        ]:
            if col not in df.columns:
                df[col] = 0

        df["popularity_score"] = (
            df["stars"] * 0.6 +
            df["forks"] * 0.3 +
            df["watchers"] * 0.1
        )

        self.datasets["repository_master"] = df

        print("Popularity Features Added.")

        return self.datasets