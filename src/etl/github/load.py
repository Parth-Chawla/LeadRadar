from helper import GitHubHelper


class GitHubLoader:
    """
    Saves the processed GitHub datasets.
    """

    def __init__(self, datasets):

        self.datasets = datasets
        self.helper = GitHubHelper()

    def load(self):

        print("\n" + "=" * 60)
        print("GITHUB LOADING")
        print("=" * 60)

        # Save Master Dataset
        self.helper.save_csv(
            self.datasets["master"],
            "github_master.csv",
            folder="master"
        )

        print("\nGitHub ETL Completed Successfully.")