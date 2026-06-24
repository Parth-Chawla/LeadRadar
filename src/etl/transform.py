from transformers.job_transformer import JobTransformer
from transformers.company_transformer import CompanyTransformer
from transformers.skill_transformer import SkillTransformer
from transformers.industry_transformer import IndustryTransformer
from transformers.employee_transformer import EmployeeTransformer
from transformers.speciality_transformer import SpecialityTransformer
from transformers.benefit_transformer import BenefitTransformer


class LinkedInTransformer:
    """
    Main transformation orchestrator.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def transform(self):

        # Clean Job Postings
        job = JobTransformer(self.datasets)
        self.datasets = job.clean()

        # Merge Company Information
        company = CompanyTransformer(self.datasets)
        self.datasets = company.merge()

        # Merge Skills
        skills = SkillTransformer(self.datasets)
        self.datasets = skills.merge()

        # Merge Company Industries
        industry = IndustryTransformer(self.datasets)
        self.datasets = industry.merge()

        # Merge Employee Statistics
        employee = EmployeeTransformer(self.datasets)
        self.datasets = employee.merge()

        # Merge Company Specialities
        speciality = SpecialityTransformer(self.datasets)
        self.datasets = speciality.merge()

        # Merge Benefits
        benefit = BenefitTransformer(self.datasets)
        self.datasets = benefit.merge()

        print("\nTransformation Completed Successfully.")

        return self.datasets