from pathlib import Path
import pandas as pd


class InsightsHelper:
    """
    Helper class for Insights Module.
    """

    def __init__(self):

        self.dataset_path = Path(
            "dataset/processed/leadradar_features.csv"
        )

        self.output_folder = Path(
            "reports/insights"
        )

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def load_dataset(self):

        print("\nLoading Feature Dataset...")

        if not self.dataset_path.exists():
            raise FileNotFoundError(
                f"{self.dataset_path} not found."
            )

        df = pd.read_csv(self.dataset_path)

        print(
            f"Loaded {df.shape[0]} rows and {df.shape[1]} columns."
        )

        return df

    def save_csv(self, dataframe, filename):

        dataframe.to_csv(
            self.output_folder / filename,
            index=False
        )

        print(f"Saved -> {filename}")