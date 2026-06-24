import pandas as pd
from schema import UNIVERSAL_SCHEMA


class UnifiedMapper:

    def __init__(self, linkedin, github, stackoverflow):
        self.linkedin = linkedin.copy()
        self.github = github.copy()
        self.stackoverflow = stackoverflow.copy()

    # -----------------------------------------------------

    def create_empty_schema(self, df):

        new_df = pd.DataFrame()

        for column in UNIVERSAL_SCHEMA.keys():

            if column in df.columns:
                new_df[column] = df[column]
            else:
                new_df[column] = UNIVERSAL_SCHEMA[column]

        return new_df

    # -----------------------------------------------------

    def map_linkedin(self):

        print("Mapping LinkedIn...")

        df = self.linkedin.copy()

        rename = {
            "title": "title",
            "name": "company",
            "description_y": "description",
            "location": "location",
            "industry": "industry",
            "skills": "skills",
        }

        available = {}

        for old, new in rename.items():
            if old in df.columns:
                available[old] = new

        df = df.rename(columns=available)

        df = self.create_empty_schema(df)

        df["source"] = "LinkedIn"
        df["entity_type"] = "Job"

        return df

    # -----------------------------------------------------

    def map_github(self):

        print("Mapping GitHub...")

        df = self.github.copy()

        rename = {
            "repo_name": "title",
            "primary_language": "primary_language",
            "languages": "languages",
            "created_at": "created_at",
            "popularity_score": "popularity_score",
            "activity_score": "activity_score",
        }

        available = {}

        for old, new in rename.items():
            if old in df.columns:
                available[old] = new

        df = df.rename(columns=available)

        if "primary_language" in df.columns:
            df["skills"] = df["primary_language"]

        df["company"] = "GitHub Repository"
        df["industry"] = "Software Development"
        df["source"] = "GitHub"
        df["entity_type"] = "Repository"

        df = self.create_empty_schema(df)

        return df

    # -----------------------------------------------------

    def map_stackoverflow(self):

        print("Mapping StackOverflow...")

        df = self.stackoverflow.copy()

        rename = {
            "developer_type": "title",
            "country": "location",
            "industry": "industry",
            "languages": "languages",
            "frameworks": "frameworks",
            "databases": "databases",
            "cloud_platforms": "cloud",
            "developer_tools": "developer_tools",
            "ai_tools": "ai_tools",
            "experience_level": "experience",
            "salary": "salary",
        }

        available = {}

        for old, new in rename.items():
            if old in df.columns:
                available[old] = new

        df = df.rename(columns=available)

        if "languages" in df.columns:
            df["skills"] = df["languages"]

        df["company"] = "Unknown"
        df["source"] = "StackOverflow"
        df["entity_type"] = "Developer"

        df = self.create_empty_schema(df)

        return df

    # -----------------------------------------------------

    def transform(self):

        linkedin = self.map_linkedin()
        github = self.map_github()
        stackoverflow = self.map_stackoverflow()

        unified = pd.concat(
            [linkedin, github, stackoverflow],
            ignore_index=True
        )

        print()
        print("Unified Shape :", unified.shape)

        return unified