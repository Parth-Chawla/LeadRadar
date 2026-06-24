from extract import StackOverflowExtractor
from transform import StackOverflowTransformer
from load import StackOverflowLoader


def main():

    print("=" * 70)
    print("LEADRADAR STACK OVERFLOW ETL PIPELINE")
    print("=" * 70)

    # --------------------------------------------------
    # Extract
    # --------------------------------------------------

    extractor = StackOverflowExtractor()

    dataframe = extractor.extract()

    # --------------------------------------------------
    # Transform
    # --------------------------------------------------

    transformer = StackOverflowTransformer(dataframe)

    dataframe = transformer.transform()

    # --------------------------------------------------
    # Load
    # --------------------------------------------------

    loader = StackOverflowLoader()

    loader.load(dataframe)

    print("\n" + "=" * 70)
    print("STACK OVERFLOW ETL COMPLETED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()