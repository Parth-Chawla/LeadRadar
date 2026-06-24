import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from helper import KnowledgeHelper


class IndustryBuilder:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def build(self):

        print("\nBuilding Industry Dictionary...")

        if "industry" not in self.df.columns:
            print("industry column not found.")
            return

        industries = (
            self.df["industry"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        industries = industries[
            (industries != "")
            & (industries != "Unknown")
        ]

        dictionary = (
            industries
            .value_counts()
            .reset_index()
        )

        dictionary.columns = [
            "industry",
            "frequency"
        ]

        print(f"Unique Industries : {len(dictionary):,}")

        KnowledgeHelper.save_dictionary(
            dictionary,
            "industries.csv"
        )

        return dictionary