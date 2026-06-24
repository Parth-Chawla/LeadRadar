class UnifiedLoader:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    def load(self):

        output_path = "dataset/unified/unified_dataset.csv"

        self.df.to_csv(
            output_path,
            index=False
        )

        print("\n" + "=" * 70)
        print("UNIFIED DATASET LOADED")
        print("=" * 70)
        print(f"Saved -> {output_path}")

        return self.df