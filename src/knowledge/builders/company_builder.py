import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from helper import KnowledgeHelper


class CompanyBuilder:

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def build(self):

        print("\nBuilding Company Dictionary...")

        if "company" not in self.df.columns:
            print("company column not found.")
            return

        companies = (
            self.df["company"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        companies = companies[
            (companies != "")
            & (companies != "Unknown")
        ]

        dictionary = (
            companies
            .value_counts()
            .reset_index()
        )

        dictionary.columns = [
            "company",
            "frequency"
        ]

        print(f"Unique Companies : {len(dictionary):,}")

        KnowledgeHelper.save_dictionary(
            dictionary,
            "companies.csv"
        )

        return dictionary