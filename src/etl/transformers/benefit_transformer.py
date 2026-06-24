class BenefitTransformer:
    """
    Handles merging job benefits into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Benefits...")

        master = self.datasets["master"]
        benefits = self.datasets["benefits"]

        grouped = (
            benefits
            .groupby("job_id")["type"]
            .apply(lambda x: ", ".join(sorted(set(x))))
            .reset_index()
        )

        grouped.rename(
            columns={"type": "benefits"},
            inplace=True
        )

        master = master.merge(
            grouped,
            on="job_id",
            how="left"
        )

        master["benefits"] = master["benefits"].fillna("")

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets