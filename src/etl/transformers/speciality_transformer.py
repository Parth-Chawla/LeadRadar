class SpecialityTransformer:
    """
    Handles merging company specialities into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Company Specialities...")

        master = self.datasets["master"]
        specialities = self.datasets["company_specialities"]

        grouped = (
            specialities
            .groupby("company_id")["speciality"]
            .apply(lambda x: ", ".join(sorted(set(x))))
            .reset_index()
        )

        master = master.merge(
            grouped,
            on="company_id",
            how="left"
        )

        master["speciality"] = master["speciality"].fillna("")

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets