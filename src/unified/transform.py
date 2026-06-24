class UnifiedTransformer:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    def transform(self):

        print("\nCleaning Unified Dataset...")

        # -------------------------------------
        # Fill Missing Values
        # -------------------------------------

        object_columns = self.df.select_dtypes(include=["object"]).columns

        self.df[object_columns] = self.df[object_columns].fillna("Unknown")

        # -------------------------------------
        # Remove Duplicates
        # -------------------------------------

        before = len(self.df)

        self.df.drop_duplicates(
            inplace=True
        )

        after = len(self.df)

        print(f"Removed Duplicates : {before-after}")

        self.df.reset_index(
            drop=True,
            inplace=True
        )

        print(f"Rows    : {len(self.df):,}")

        print(f"Columns : {len(self.df.columns)}")

        print("\nUnified Dataset Ready.")

        return self.df