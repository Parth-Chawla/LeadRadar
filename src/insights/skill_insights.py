class SkillInsights:

    """
    Skill-related insights.
    """

    def __init__(self, dataframe):

        self.df = dataframe

    def generate(self):

        print("\nGenerating Skill Insights...")

        reports = {}

        if "skills" in self.df.columns:

            skills = (

                self.df["skills"]

                .str.split(",")

                .explode()

                .str.strip()

                .value_counts()

                .head(20)

                .reset_index()

            )

            skills.columns = [

                "skill",
                "job_count"

            ]

            reports["top_skills"] = skills

        if "primary_skill" in self.df.columns:

            primary = (

                self.df["primary_skill"]

                .value_counts()

                .head(20)

                .reset_index()

            )

            primary.columns = [

                "primary_skill",
                "count"

            ]

            reports["primary_skills"] = primary

        print("Skill Insights Generated.")

        return reports