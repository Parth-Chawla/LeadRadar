from helper import KnowledgeHelper

from builders.skills_builder import SkillsBuilder
from builders.company_builder import CompanyBuilder
from builders.industry_builder import IndustryBuilder
from builders.location_builder import LocationBuilder
from builders.technology_builder import TechnologyBuilder


def main():

    print("=" * 70)
    print("LEADRADAR KNOWLEDGE LAYER V2")
    print("=" * 70)

    helper = KnowledgeHelper()

    df = helper.load_dataset()

    print("\nUnified Dataset Loaded Successfully.")

    print(f"Rows    : {len(df):,}")
    print(f"Columns : {len(df.columns)}")

    print("\n" + "=" * 70)
    print("BUILDING KNOWLEDGE DICTIONARIES")
    print("=" * 70)

    SkillsBuilder(df).build()

    CompanyBuilder(df).build()

    IndustryBuilder(df).build()

    LocationBuilder(df).build()

    TechnologyBuilder(df).build()

    print("\n" + "=" * 70)
    print("KNOWLEDGE LAYER COMPLETED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()