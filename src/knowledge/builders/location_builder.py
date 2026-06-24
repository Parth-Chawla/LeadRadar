import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from helper import KnowledgeHelper


class LocationBuilder:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def build(self):

        print("\nBuilding Location Dictionary...")

        if "location" not in self.df.columns:
            print("location column not found.")
            return

        locations = (
            self.df["location"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        locations = locations[
            (locations != "")
            & (locations != "Unknown")
        ]

        dictionary = (
            locations
            .value_counts()
            .reset_index()
        )

        dictionary.columns = [
            "location",
            "frequency"
        ]

        print(f"Unique Locations : {len(dictionary):,}")

        KnowledgeHelper.save_dictionary(
            dictionary,
            "locations.csv"
        )

        return dictionary