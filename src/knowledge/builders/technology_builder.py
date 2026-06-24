import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from helper import KnowledgeHelper


class TechnologyBuilder:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def split(self, value):

        if pd.isna(value):
            return []

        value = str(value).strip()

        if value == "" or value == "Unknown":
            return []

        return [
            x.strip()
            for x in value.split(";")
            if x.strip()
        ]

    def build(self):

        print("\nBuilding Technology Dictionary...")

        technologies = []

        columns = [
            "skills",
            "primary_language",
            "primary_framework",
            "primary_database",
            "primary_cloud",
            "primary_ai_tool",
            "primary_developer_tool"
        ]

        for column in columns:

            if column not in self.df.columns:
                continue

            for value in self.df[column]:
                technologies.extend(
                    self.split(value)
                )

        dictionary = (
            pd.Series(technologies)
            .value_counts()
            .reset_index()
        )

        dictionary.columns = [
            "technology",
            "frequency"
        ]

        print(f"Unique Technologies : {len(dictionary):,}")

        KnowledgeHelper.save_dictionary(
            dictionary,
            "technologies.csv"
        )

        return dictionary