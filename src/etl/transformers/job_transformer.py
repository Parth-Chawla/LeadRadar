class JobTransformer:
    """
    Handles cleaning and preprocessing of job postings.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def clean(self):

        jobs = self.datasets["job_postings"].copy()

        print("\nCleaning Job Postings...")

        jobs = jobs.drop_duplicates(subset="job_id")

        jobs = jobs.dropna(subset=["title"])

        jobs["description"] = jobs["description"].fillna("")

        jobs["location"] = jobs["location"].fillna("Unknown")

        salary_columns = [
            "max_salary",
            "med_salary",
            "min_salary"
        ]

        for column in salary_columns:
            if column in jobs.columns:
                jobs[column] = jobs[column].fillna(0)

        self.datasets["job_postings"] = jobs

        print(f"Remaining Job Records : {len(jobs)}")

        return self.datasets