from pathlib import Path
import pandas as pd


class GitHubHelper:

    def __init__(self):

        self.raw_path = Path(
            "dataset/external/github/raw"
        )

        self.processed_path = Path(
            "dataset/external/github/processed"
        )

        self.master_path = Path(
            "dataset/external/github/master"
        )

        self.processed_path.mkdir(
            parents=True,
            exist_ok=True
        )

        self.master_path.mkdir(
            parents=True,
            exist_ok=True
        )

    def load_csv(self, filename):

        path = self.raw_path / filename

        print(f"Loading {filename}...")

        df = pd.read_csv(path)

        print(f"Loaded {df.shape[0]} rows.")

        return df

    def save_csv(self, dataframe, filename, folder="processed"):

        if folder == "processed":
            path = self.processed_path / filename
        else:
            path = self.master_path / filename

        dataframe.to_csv(
            path,
            index=False
        )

        print(f"Saved -> {path}")