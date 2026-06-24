from pathlib import Path
import pandas as pd


class FeatureHelper:
    """
    Helper class for loading and saving feature datasets.
    """

    def __init__(self):

        self.master_path = Path("dataset/master/leadradar_master.csv")
        self.output_path = Path("dataset/processed/leadradar_features.csv")

    def load_master_dataset(self):

        print("\nLoading Master Dataset...")

        if not self.master_path.exists():
            raise FileNotFoundError(
                f"Master dataset not found: {self.master_path}"
            )

        master = pd.read_csv(self.master_path)

        print(f"Loaded {master.shape[0]} rows and {master.shape[1]} columns.")

        return master

    def save_dataset(self, dataframe):

        print("\nSaving Feature Engineered Dataset...")

        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        dataframe.to_csv(
            self.output_path,
            index=False
        )

        print(f"Saved Successfully -> {self.output_path}")

        return self.output_path