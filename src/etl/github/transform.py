from transformers.repository_transformer import RepositoryTransformer
from transformers.language_transformer import LanguageTransformer
from transformers.popularity_transformer import PopularityTransformer
from transformers.activity_transformer import ActivityTransformer


class GitHubTransformer:

    def __init__(self, datasets):
        self.datasets = datasets

    def transform(self):

        repo = RepositoryTransformer(self.datasets)
        self.datasets = repo.clean()

        language = LanguageTransformer(self.datasets)
        self.datasets = language.transform()

        popularity = PopularityTransformer(self.datasets)
        self.datasets = popularity.transform()

        activity = ActivityTransformer(self.datasets)
        self.datasets = activity.transform()

        self.datasets["master"] = self.datasets["repository_master"]

        print("\nGitHub Transformation Completed Successfully.")

        return self.datasets