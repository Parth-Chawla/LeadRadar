class IndustryTransformer:
    """
    Handles merging company industries into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Company Industries...")

        master = self.datasets["master"]
        company_industries = self.datasets["company_industries"]

        # Remove duplicate company entries
        company_industries = company_industries.drop_duplicates(
            subset="company_id"
        )

        # Merge with master
        master = master.merge(
            company_industries,
            on="company_id",
            how="left"
        )

        master["industry"] = master["industry"].fillna("Unknown")

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets