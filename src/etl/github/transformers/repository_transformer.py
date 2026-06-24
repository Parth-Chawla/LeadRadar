import pandas as pd


class RepositoryTransformer:
    """
    Cleans and standardizes GitHub repository metadata.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def clean(self):

        print("\nCleaning Repository Metadata...")

        df = self.datasets["repository_data"].copy()

        # ----------------------------------------------------
        # Standardize column names
        # ----------------------------------------------------
        df.columns = (
            df.columns
            .str.lower()
            .str.strip()
            .str.replace(" ", "_")
        )

        # ----------------------------------------------------
        # Rename columns
        # ----------------------------------------------------
        rename_map = {
            "name": "repo_name",
            "primary_language": "primary_language",
            "languages": "languages",
            "created_at": "created_at",
            "licence": "license",
            "license": "license",
            "watchers": "watchers",
            "stars_count": "stars",
            "forks_count": "forks",
            "commit_count": "commit_count",
            "pull_requests": "pull_requests"
        }

        df.rename(columns=rename_map, inplace=True)

        # ----------------------------------------------------
        # Create missing columns if absent
        # ----------------------------------------------------
        required_columns = [
            "repo_name",
            "primary_language",
            "languages",
            "stars",
            "forks",
            "watchers",
            "commit_count",
            "pull_requests",
            "license",
            "created_at"
        ]

        for column in required_columns:

            if column not in df.columns:

                if column in [
                    "stars",
                    "forks",
                    "watchers",
                    "commit_count",
                    "pull_requests"
                ]:
                    df[column] = 0
                else:
                    df[column] = "Unknown"

        # ----------------------------------------------------
        # Fill missing values
        # ----------------------------------------------------
        object_columns = df.select_dtypes(include="object").columns

        df[object_columns] = (
            df[object_columns]
            .fillna("Unknown")
        )

        numeric_columns = df.select_dtypes(include="number").columns

        df[numeric_columns] = (
            df[numeric_columns]
            .fillna(0)
        )

        # ----------------------------------------------------
        # Remove duplicate repositories
        # ----------------------------------------------------
        df.drop_duplicates(
            subset="repo_name",
            inplace=True
        )

        # ----------------------------------------------------
        # Keep only useful columns
        # ----------------------------------------------------
        df = df[
            [
                "repo_name",
                "primary_language",
                "languages",
                "stars",
                "forks",
                "watchers",
                "commit_count",
                "pull_requests",
                "license",
                "created_at"
            ]
        ]

        print(f"\nRepositories Loaded : {len(df):,}")

        print("\nRepository Columns:")
        print(df.columns.tolist())

        self.datasets["repository_master"] = df

        return self.datasets