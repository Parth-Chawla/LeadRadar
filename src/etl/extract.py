from pathlib import Path
import pandas as pd


class LinkedInExtractor:
    """
    Extracts all LinkedIn dataset CSV files.
    """

    def __init__(self, dataset_path: str):
        """
        Initialize the extractor with the dataset directory.

        Example:
        dataset_path = "dataset/external/linkedin"
        """
        self.dataset_path = Path(dataset_path)

    def load_csv(self, filename: str) -> pd.DataFrame:
        """
        Load a single CSV file.

        Parameters:
            filename (str): Name of the CSV file.

        Returns:
            pd.DataFrame
        """
        file_path = self.dataset_path / filename

        if not file_path.exists():
            raise FileNotFoundError(f"{filename} not found at {file_path}")

        print(f"Loading {filename}...")

        return pd.read_csv(file_path)

    def extract(self) -> dict:
        """
        Load all LinkedIn dataset CSV files.

        Returns:
            dict: Dictionary containing all DataFrames.
        """

        csv_files = [
            "job_postings.csv",
            "companies.csv",
            "benefits.csv",
            "job_skills.csv",
            "job_industries.csv",
            "company_industries.csv",
            "company_specialities.csv",
            "employee_counts.csv",
        ]

        datasets = {}

        for file in csv_files:
            key = file.replace(".csv", "")
            datasets[key] = self.load_csv(file)

        print("\nAll LinkedIn datasets loaded successfully.")

        return datasets