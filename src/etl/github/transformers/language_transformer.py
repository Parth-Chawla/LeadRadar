import pandas as pd


class LanguageTransformer:
    """
    Creates language-related features safely.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def transform(self):

        print("\nCreating Language Features...")

        df = self.datasets["repository_master"].copy()

        # ----------------------------------------
        # Debug: Show available columns
        # ----------------------------------------
        print("\nAvailable Columns:")
        print(df.columns.tolist())

        # ----------------------------------------
        # Find the language column automatically
        # ----------------------------------------
        language_column = None

        possible_columns = [
            "languages",
            "primary_language",
            "language"
        ]

        for col in possible_columns:
            if col in df.columns:
                language_column = col
                break

        # ----------------------------------------
        # Create language features
        # ----------------------------------------
        if language_column:

            df[language_column] = (
                df[language_column]
                .fillna("Unknown")
                .astype(str)
            )

            df["language_count"] = (
                df[language_column]
                .str.count(",") + 1
            )

            df.loc[
                df[language_column] == "Unknown",
                "language_count"
            ] = 0

        else:

            print("\nNo language column found.")
            print("Creating default language features.")

            df["language_count"] = 0

        # ----------------------------------------
        # Multi-language repository
        # ----------------------------------------
        df["multi_language"] = (
            df["language_count"] > 1
        ).astype(int)

        print("Language Features Added Successfully.")

        self.datasets["repository_master"] = df

        return self.datasets