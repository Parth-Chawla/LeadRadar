from extract import GitHubExtractor
from transform import GitHubTransformer
from load import GitHubLoader


def main():

    print("=" * 70)
    print("LEADRADAR GITHUB ETL PIPELINE")
    print("=" * 70)

    # Extract
    extractor = GitHubExtractor()
    datasets = extractor.extract()

    # Transform
    transformer = GitHubTransformer(datasets)
    datasets = transformer.transform()

    # Load
    loader = GitHubLoader(datasets)
    loader.load()

    print("\n" + "=" * 70)
    print("GITHUB ETL FINISHED")
    print("=" * 70)


if __name__ == "__main__":
    main()