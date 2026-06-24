from helper import AnalysisHelper
from missing_values import MissingValueAnalysis
from salary_analysis import SalaryAnalysis
from skills_analysis import SkillsAnalysis
from company_analysis import CompanyAnalysis
from location_analysis import LocationAnalysis
from visualization import Visualization


def main():

    print("=" * 70)
    print("LEADRADAR EDA PIPELINE")
    print("=" * 70)

    # --------------------------------------------------
    # Load Dataset
    # --------------------------------------------------

    helper = AnalysisHelper()

    df = helper.load_dataset()

    visualizer = Visualization()

    # --------------------------------------------------
    # Missing Values
    # --------------------------------------------------

    missing = MissingValueAnalysis(df)

    missing_report = missing.analyze()

    helper.save_csv(
        missing_report,
        "missing_values.csv"
    )

    # --------------------------------------------------
    # Salary Analysis
    # --------------------------------------------------

    salary = SalaryAnalysis(df)

    salary_report = salary.analyze()

    helper.save_csv(
        salary_report,
        "salary_statistics.csv"
    )

    if "avg_salary" in df.columns:

        visualizer.histogram(
            df,
            "avg_salary",
            "Average Salary Distribution",
            "salary_distribution.png"
        )

    # --------------------------------------------------
    # Skills Analysis
    # --------------------------------------------------

    skills = SkillsAnalysis(df)

    skills_report = skills.analyze()

    helper.save_csv(
        skills_report,
        "top_skills.csv"
    )

    visualizer.bar_chart(
        skills_report,
        "skill",
        "count",
        "Top Skills",
        "top_skills.png"
    )

    # --------------------------------------------------
    # Company Analysis
    # --------------------------------------------------

    company = CompanyAnalysis(df)

    company_reports = company.analyze()

    for name, report in company_reports.items():

        helper.save_csv(
            report,
            f"{name}.csv"
        )

    if "top_companies" in company_reports:

        visualizer.bar_chart(
            company_reports["top_companies"],
            "company_name",
            "job_count",
            "Top Companies",
            "top_companies.png"
        )

    # --------------------------------------------------
    # Location Analysis
    # --------------------------------------------------

    location = LocationAnalysis(df)

    location_reports = location.analyze()

    for name, report in location_reports.items():

        helper.save_csv(
            report,
            f"{name}.csv"
        )

    if "top_locations" in location_reports:

        visualizer.bar_chart(
            location_reports["top_locations"],
            "location",
            "job_count",
            "Top Hiring Locations",
            "top_locations.png"
        )

    # --------------------------------------------------
    # Summary
    # --------------------------------------------------

    summary = f"""
LeadRadar EDA Summary

Rows      : {df.shape[0]}
Columns   : {df.shape[1]}

Missing Value Report Generated
Salary Analysis Generated
Skills Analysis Generated
Company Analysis Generated
Location Analysis Generated

Charts Generated Successfully.
"""

    helper.save_summary(
        summary,
        "eda_report.txt"
    )

    print("\n" + "=" * 70)
    print("EDA COMPLETED SUCCESSFULLY")
    print("=" * 70)

    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")

    print("\nReports saved in reports/")
    print("Charts saved in reports/charts/")


if __name__ == "__main__":
    main()