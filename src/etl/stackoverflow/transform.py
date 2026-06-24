import pandas as pd

from transformers.technology_transformer import TechnologyTransformer
from transformers.experience_transformer import ExperienceTransformer


class StackOverflowTransformer:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    def transform(self):

        print("\n" + "=" * 70)
        print("STACK OVERFLOW TRANSFORMATION")
        print("=" * 70)

        required_columns = [

            "ResponseId",
            "MainBranch",
            "Employment",
            "RemoteWork",
            "EdLevel",
            "YearsCode",
            "YearsCodePro",
            "DevType",
            "Country",

            "LanguageHaveWorkedWith",
            "LanguageWantToWorkWith",

            "DatabaseHaveWorkedWith",
            "DatabaseWantToWorkWith",

            "PlatformHaveWorkedWith",
            "PlatformWantToWorkWith",

            "WebframeHaveWorkedWith",
            "WebframeWantToWorkWith",

            "EmbeddedHaveWorkedWith",
            "EmbeddedWantToWorkWith",

            "MiscTechHaveWorkedWith",
            "MiscTechWantToWorkWith",

            "ToolsTechHaveWorkedWith",
            "ToolsTechWantToWorkWith",

            "AISearchDevHaveWorkedWith",
            "AISearchDevWantToWorkWith",

            "Industry",

            "ConvertedCompYearly"

        ]

        available = [

            column

            for column in required_columns

            if column in self.df.columns

        ]

        self.df = self.df[available]

        print(f"\nSelected Columns : {len(self.df.columns)}")

        rename_map = {

            "ResponseId": "developer_id",
            "DevType": "developer_type",
            "Country": "country",
            "Employment": "employment",
            "RemoteWork": "remote_work",
            "EdLevel": "education",
            "YearsCode": "years_code",
            "YearsCodePro": "years_professional",
            "Industry": "industry",
            "ConvertedCompYearly": "salary",

            "LanguageHaveWorkedWith": "languages",
            "LanguageWantToWorkWith": "wanted_languages",

            "DatabaseHaveWorkedWith": "databases",
            "DatabaseWantToWorkWith": "wanted_databases",

            "PlatformHaveWorkedWith": "cloud_platforms",
            "PlatformWantToWorkWith": "wanted_cloud_platforms",

            "WebframeHaveWorkedWith": "frameworks",
            "WebframeWantToWorkWith": "wanted_frameworks",

            "EmbeddedHaveWorkedWith": "embedded",
            "EmbeddedWantToWorkWith": "wanted_embedded",

            "MiscTechHaveWorkedWith": "technologies",
            "MiscTechWantToWorkWith": "wanted_technologies",

            "ToolsTechHaveWorkedWith": "developer_tools",
            "ToolsTechWantToWorkWith": "wanted_developer_tools",

            "AISearchDevHaveWorkedWith": "ai_tools",
            "AISearchDevWantToWorkWith": "wanted_ai_tools"

        }

        self.df.rename(
            columns=rename_map,
            inplace=True
        )

        # ---------------------------------------------------
        # Fill Missing Values
        # ---------------------------------------------------

        object_columns = self.df.select_dtypes(include=["object"]).columns
        numeric_columns = self.df.select_dtypes(include=["number"]).columns

        self.df[object_columns] = self.df[object_columns].fillna("Unknown")
        self.df[numeric_columns] = self.df[numeric_columns].fillna(0)

        # ---------------------------------------------------
        # Remove Duplicates
        # ---------------------------------------------------

        before = len(self.df)

        self.df.drop_duplicates(
            subset=["developer_id"],
            inplace=True
        )

        after = len(self.df)

        print(f"Removed Duplicates : {before-after}")

        self.df.reset_index(
            drop=True,
            inplace=True
        )

        # ===================================================
        # FEATURE ENGINEERING
        # ===================================================

        tech = TechnologyTransformer(self.df)
        self.df = tech.transform()

        exp = ExperienceTransformer(self.df)
        self.df = exp.transform()

        print("\nFeature Engineering Completed.")

        print(f"\nFinal Rows : {len(self.df):,}")
        print(f"Final Columns : {len(self.df.columns)}")

        print("\nTransformation Completed Successfully.")

        return self.df