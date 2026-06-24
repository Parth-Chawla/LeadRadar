class CompanyTransformer:
    """
    Handles merging company information into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Company Information...")

        jobs = self.datasets["job_postings"]
        companies = self.datasets["companies"]

        master = jobs.merge(
            companies,
            on="company_id",
            how="left"
        )

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets