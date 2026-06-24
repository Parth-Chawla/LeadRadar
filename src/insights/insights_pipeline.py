from helper import InsightsHelper
from salary_insights import SalaryInsights
from skill_insights import SkillInsights
from company_insights import CompanyInsights
from location_insights import LocationInsights
from industry_insights import IndustryInsights
from experience_insights import ExperienceInsights


def save_reports(helper, reports):

    for filename, dataframe in reports.items():

        helper.save_csv(
            dataframe,
            f"{filename}.csv"
        )


def main():

    print("=" * 70)
    print("LEADRADAR INSIGHTS PIPELINE")
    print("=" * 70)

    helper = InsightsHelper()

    df = helper.load_dataset()

    # Salary Insights
    salary = SalaryInsights(df)
    save_reports(helper, salary.generate())

    # Skill Insights
    skills = SkillInsights(df)
    save_reports(helper, skills.generate())

    # Company Insights
    company = CompanyInsights(df)
    save_reports(helper, company.generate())

    # Location Insights
    location = LocationInsights(df)
    save_reports(helper, location.generate())

    # Industry Insights
    industry = IndustryInsights(df)
    save_reports(helper, industry.generate())

    # Experience Insights
    experience = ExperienceInsights(df)
    save_reports(helper, experience.generate())

    print("\n" + "=" * 70)
    print("INSIGHTS GENERATED SUCCESSFULLY")
    print("=" * 70)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")
    print("\nReports saved in reports/insights/")


if __name__ == "__main__":
    main()