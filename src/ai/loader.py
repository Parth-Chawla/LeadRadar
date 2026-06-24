from helper import AIHelper


class AILoader:

    def __init__(self):

        self.dataset = None

        self.skills = None
        self.companies = None
        self.locations = None
        self.industries = None
        self.technologies = None

    def load(self):

        print("=" * 70)
        print("LOADING AI RESOURCES")
        print("=" * 70)

        self.dataset = AIHelper.load_dataset()

        self.skills = AIHelper.load_dictionary("skills.csv")

        self.companies = AIHelper.load_dictionary("companies.csv")

        self.locations = AIHelper.load_dictionary("locations.csv")

        self.industries = AIHelper.load_dictionary("industries.csv")

        self.technologies = AIHelper.load_dictionary("technologies.csv")

        print("\nAI Resources Loaded Successfully.")

        return {
            "dataset": self.dataset,
            "skills": self.skills,
            "companies": self.companies,
            "locations": self.locations,
            "industries": self.industries,
            "technologies": self.technologies
        }