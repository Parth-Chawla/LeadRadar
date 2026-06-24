import pandas as pd
from pathlib import Path


class StackOverflowExtractor:

    def __init__(self):

        self.dataset_path = Path(
            "dataset/external/stackoverflow/raw/survey_results_public.csv"
        )

    def extract(self):

        print("=" * 70)
        print("STACK OVERFLOW EXTRACTION")
        print("=" * 70)

        if not self.dataset_path.exists():

            raise FileNotFoundError(
                f"\nDataset not found:\n{self.dataset_path}"
            )

        print("Loading survey_results_public.csv...")

        df = pd.read_csv(
            self.dataset_path,
            low_memory=False
        )

        print(f"Loaded {len(df):,} rows.")
        print(f"Loaded {len(df.columns)} columns.")

        return df