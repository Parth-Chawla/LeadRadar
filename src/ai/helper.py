import pandas as pd


class AIHelper:

    @staticmethod
    def load_dataset():

        print("Loading Unified Dataset...")

        df = pd.read_csv(
            "dataset/unified/unified_dataset.csv",
            low_memory=False
        )

        print(f"Rows : {len(df):,}")
        print(f"Columns : {len(df.columns)}")

        return df

    @staticmethod
    def load_dictionary(filename):

        path = f"dataset/dictionaries/{filename}"

        df = pd.read_csv(path)

        print(f"Loaded {filename} ({len(df):,} rows)")

        return df