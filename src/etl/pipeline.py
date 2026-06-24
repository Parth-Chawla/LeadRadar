from extract import LinkedInExtractor
from transform import LinkedInTransformer


def main():
    """
    LeadRadar ETL Pipeline
    """

    dataset_path = "dataset/external/linkedin"

    print("=" * 70)
    print("LEADRADAR ETL PIPELINE")
    print("=" * 70)

    # ==========================================================
    # EXTRACT
    # ==========================================================

    extractor = LinkedInExtractor(dataset_path)
    datasets = extractor.extract()

    print("\nExtraction Completed Successfully.")

    # ==========================================================
    # TRANSFORM
    # ==========================================================

    transformer = LinkedInTransformer(datasets)
    transformed_data = transformer.transform()

    master = transformed_data["master"]

    # ==========================================================
    # MASTER DATASET SUMMARY
    # ==========================================================

    print("\n" + "=" * 70)
    print("MASTER DATASET SUMMARY")
    print("=" * 70)

    print(f"Rows    : {master.shape[0]}")
    print(f"Columns : {master.shape[1]}")

    # ==========================================================
    # COLUMN NAMES
    # ==========================================================

    print("\nColumns:")
    print(master.columns.tolist())

    # ==========================================================
    # PREVIEW
    # ==========================================================

    print("\n" + "=" * 70)
    print("MASTER DATASET PREVIEW")
    print("=" * 70)

    preview_columns = [
        "job_id",
        "title",
        "company_id",
        "location",
        "skills"
    ]

    available_columns = [
        col for col in preview_columns if col in master.columns
    ]

    print(master[available_columns].head(10))

    # ==========================================================
    # DATA TYPES
    # ==========================================================

    print("\n" + "=" * 70)
    print("DATA TYPES")
    print("=" * 70)

    print(master.dtypes)

    # ==========================================================
    # MISSING VALUES
    # ==========================================================

    print("\n" + "=" * 70)
    print("MISSING VALUES")
    print("=" * 70)

    print(master.isnull().sum())

    # ==========================================================
    # SAVE MASTER DATASET
    # ==========================================================

    output_path = "dataset/master/leadradar_master.csv"

    master.to_csv(output_path, index=False)

    print("\n" + "=" * 70)
    print("MASTER DATASET SAVED")
    print("=" * 70)

    print(f"Saved Successfully -> {output_path}")

    print("\nETL Pipeline Completed Successfully.")


if __name__ == "__main__":
    main()