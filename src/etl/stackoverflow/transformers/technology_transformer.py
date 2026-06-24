import pandas as pd
from pathlib import Path


class TechnologyTransformer:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

        self.output = Path("dataset/dictionaries")

        self.output.mkdir(
            parents=True,
            exist_ok=True
        )

    # -------------------------------------------------

    def split_values(self, value):

        if pd.isna(value):
            return []

        value = str(value)

        if value == "Unknown":
            return []

        return [

            item.strip()

            for item in value.split(";")

            if item.strip()

        ]

    # -------------------------------------------------

    def create_features(self, column, prefix):

        if column not in self.df.columns:

            return

        self.df[prefix + "_count"] = (

            self.df[column]

            .apply(

                lambda x:

                len(self.split_values(x))

            )

        )

        self.df["primary_" + prefix] = (

            self.df[column]

            .apply(

                lambda x:

                self.split_values(x)[0]

                if len(self.split_values(x)) > 0

                else "Unknown"

            )

        )

    # -------------------------------------------------

    def export_dictionary(self, column, filename):

        if column not in self.df.columns:

            return

        values = []

        for row in self.df[column]:

            values.extend(

                self.split_values(row)

            )

        dictionary = (

            pd.Series(values)

            .value_counts()

            .reset_index()

        )

        dictionary.columns = [

            "technology",

            "frequency"

        ]

        dictionary.to_csv(

            self.output / filename,

            index=False

        )

    # -------------------------------------------------

    def transform(self):

        print("\nCreating Technology Features...")

        mapping = {

            "languages": "language",

            "frameworks": "framework",

            "databases": "database",

            "cloud_platforms": "cloud",

            "developer_tools": "developer_tool",

            "ai_tools": "ai_tool"

        }

        for column, prefix in mapping.items():

            self.create_features(

                column,

                prefix

            )

        self.df["technology_score"] = (

            self.df["language_count"]

            + self.df["framework_count"]

            + self.df["database_count"]

            + self.df["cloud_count"]

            + self.df["developer_tool_count"]

            + self.df["ai_tool_count"]

        )

        self.export_dictionary(

            "languages",

            "languages.csv"

        )

        self.export_dictionary(

            "frameworks",

            "frameworks.csv"

        )

        self.export_dictionary(

            "databases",

            "databases.csv"

        )

        self.export_dictionary(

            "cloud_platforms",

            "cloud.csv"

        )

        self.export_dictionary(

            "developer_tools",

            "developer_tools.csv"

        )

        self.export_dictionary(

            "ai_tools",

            "ai_tools.csv"

        )

        print("Technology Features Completed.")

        return self.df