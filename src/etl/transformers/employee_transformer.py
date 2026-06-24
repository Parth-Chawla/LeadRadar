class EmployeeTransformer:
    """
    Handles merging employee statistics into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Employee Statistics...")

        master = self.datasets["master"]
        employee_counts = self.datasets["employee_counts"]

        # Remove duplicate company records
        employee_counts = employee_counts.drop_duplicates(
            subset="company_id"
        )

        # Merge employee statistics
        master = master.merge(
            employee_counts,
            on="company_id",
            how="left"
        )

        # Fill missing values
        master["employee_count"] = master["employee_count"].fillna(0)
        master["follower_count"] = master["follower_count"].fillna(0)
        master["time_recorded"] = master["time_recorded"].fillna(0)

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets