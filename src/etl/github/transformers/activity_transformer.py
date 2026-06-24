class ActivityTransformer:
    """
    Creates repository activity features.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def transform(self):

        print("\nCreating Activity Features...")

        df = self.datasets["repository_master"].copy()

        for col in [
            "commit_count",
            "pull_requests",
            "contributors"
        ]:
            if col not in df.columns:
                df[col] = 0

        df["activity_score"] = (
            df["commit_count"] * 0.5 +
            df["pull_requests"] * 0.3 +
            df["contributors"] * 0.2
        )

        self.datasets["repository_master"] = df

        print("Activity Features Added.")

        return self.datasets