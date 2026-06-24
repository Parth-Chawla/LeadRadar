from helper import FeatureHelper
from salary_features import SalaryFeatures
from location_features import LocationFeatures
from experience_features import ExperienceFeatures
from company_features import CompanyFeatures
from skills_features import SkillsFeatures


def main():

    print("=" * 70)
    print("LEADRADAR FEATURE ENGINEERING PIPELINE")
    print("=" * 70)

    # --------------------------------------------------
    # Load Master Dataset
    # --------------------------------------------------

    helper = FeatureHelper()

    df = helper.load_master_dataset()

    # --------------------------------------------------
    # Salary Features
    # --------------------------------------------------

    salary = SalaryFeatures(df)
    df = salary.create_features()

    # --------------------------------------------------
    # Location Features
    # --------------------------------------------------

    location = LocationFeatures(df)
    df = location.create_features()

    # --------------------------------------------------
    # Experience Features
    # --------------------------------------------------

    experience = ExperienceFeatures(df)
    df = experience.create_features()

    # --------------------------------------------------
    # Company Features
    # --------------------------------------------------

    company = CompanyFeatures(df)
    df = company.create_features()

    # --------------------------------------------------
    # Skill Features
    # --------------------------------------------------

    skills = SkillsFeatures(df)
    df = skills.create_features()

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    print("\n" + "=" * 70)
    print("FEATURE DATASET SUMMARY")
    print("=" * 70)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    # --------------------------------------------------
    # Save
    # --------------------------------------------------

    helper.save_dataset(df)

    print("\nFeature Engineering Completed Successfully.")


if __name__ == "__main__":
    main()