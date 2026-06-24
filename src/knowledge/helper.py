import pandas as pd


class KnowledgeHelper:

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
    def save_dictionary(dictionary, filename):

        output = f"dataset/dictionaries/{filename}"

        dictionary.to_csv(
            output,
            index=False
        )

        print(f"Saved -> {output}")