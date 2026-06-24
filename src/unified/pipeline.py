from helper import UnifiedHelper
from mapper import UnifiedMapper
from transform import UnifiedTransformer
from loader import UnifiedLoader


def main():

    print("=" * 70)
    print("LEADRADAR UNIFIED DATA LAYER V2")
    print("=" * 70)

    # --------------------------------------------------
    # Load Datasets
    # --------------------------------------------------

    linkedin = UnifiedHelper.load_linkedin()

    github = UnifiedHelper.load_github()

    stackoverflow = UnifiedHelper.load_stackoverflow()

    # --------------------------------------------------
    # Mapping
    # --------------------------------------------------

    mapper = UnifiedMapper(

        linkedin,

        github,

        stackoverflow

    )

    unified = mapper.transform()

    # --------------------------------------------------
    # Cleaning
    # --------------------------------------------------

    transformer = UnifiedTransformer(

        unified

    )

    unified = transformer.transform()

    # --------------------------------------------------
    # Save
    # --------------------------------------------------

    loader = UnifiedLoader(

        unified

    )

    loader.load()

    print("\n" + "=" * 70)
    print("UNIFIED DATA LAYER V2 COMPLETED")
    print("=" * 70)

    print("\nDataset Summary")

    print(unified["source"].value_counts())

    print()

    print(unified["entity_type"].value_counts())

    print()

    print(unified.head())


if __name__ == "__main__":
    main()