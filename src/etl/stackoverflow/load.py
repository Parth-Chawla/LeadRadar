from pathlib import Path


class StackOverflowLoader:

    def __init__(self):

        self.output_folder = Path(
            "dataset/external/stackoverflow/master"
        )

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def load(self, dataframe):

        output_file = self.output_folder / "stackoverflow_master.csv"

        dataframe.to_csv(
            output_file,
            index=False
        )

        print("\nSaved ->", output_file)