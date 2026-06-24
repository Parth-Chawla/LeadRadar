import pandas as pd


class UnifiedHelper:

    @staticmethod
    def load_linkedin():

        print("Loading LinkedIn Master...")

        return pd.read_csv(
            "dataset/master/leadradar_master.csv",
            low_memory=False
        )

    @staticmethod
    def load_github():

        print("Loading GitHub Master...")

        return pd.read_csv(
            "dataset/external/github/master/github_master.csv",
            low_memory=False
        )

    @staticmethod
    def load_stackoverflow():

        print("Loading StackOverflow Master...")

        return pd.read_csv(
            "dataset/external/stackoverflow/master/stackoverflow_master.csv",
            low_memory=False
        )

    @staticmethod
    def save(df):

        output = "dataset/unified/unified_dataset.csv"

        df.to_csv(
            output,
            index=False
        )

        print(f"\nSaved -> {output}")