from pathlib import Path
import pandas as pd


class AnalysisHelper:
    """
    Helper class for EDA.
    Loads the feature engineered dataset
    and saves analysis reports.
    """

    def __init__(self):

        self.dataset_path = Path(
            "dataset/processed/leadradar_features.csv"
        )

        self.csv_folder = Path("reports/csv")
        self.summary_folder = Path("reports/summary")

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

        self.csv_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        dataframe.to_csv(
            self.csv_folder / filename,
            index=False
        )

    def save_summary(self, text, filename):

        self.summary_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.summary_folder / filename,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(text)