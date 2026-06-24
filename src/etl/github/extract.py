from helper import GitHubHelper


class GitHubExtractor:

    def __init__(self):

        self.helper = GitHubHelper()

    def extract(self):

        print("=" * 60)
        print("GITHUB EXTRACTION")
        print("=" * 60)

        github_dataset = self.helper.load_csv(
            "github_dataset.csv"
        )

        repository_data = self.helper.load_csv(
            "repository_data.csv"
        )

        return {
            "github_dataset": github_dataset,
            "repository_data": repository_data
        }