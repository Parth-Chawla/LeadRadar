class SkillsFeatures:
    """
    Creates skill-related engineered features.
    """

    def __init__(self, dataframe):
        self.df = dataframe.copy()

    def create_features(self):

        print("\nCreating Skill Features...")

        # Fill missing skills
        self.df["skills"] = (
            self.df["skills"]
            .fillna("")
            .astype(str)
        )

        # --------------------------------------------------
        # Clean skills
        # --------------------------------------------------

        self.df["skills"] = (
            self.df["skills"]
            .str.replace(" ,", ",", regex=False)
            .str.replace(", ", ",", regex=False)
            .str.strip(", ")
        )

        # --------------------------------------------------
        # Skill Count
        # --------------------------------------------------

        self.df["skill_count"] = self.df["skills"].apply(
            lambda x: 0 if x == "" else len(x.split(","))
        )

        # --------------------------------------------------
        # Skills Available
        # --------------------------------------------------

        self.df["skills_available"] = (
            self.df["skill_count"] > 0
        ).astype(int)

        # --------------------------------------------------
        # Primary Skill
        # --------------------------------------------------

        self.df["primary_skill"] = self.df["skills"].apply(
            lambda x: x.split(",")[0].strip() if x else "Unknown"
        )

        # --------------------------------------------------
        # High Demand Skills
        # --------------------------------------------------

        high_demand = [
            "Python",
            "SQL",
            "Machine Learning",
            "Artificial Intelligence",
            "AWS",
            "Azure",
            "Docker",
            "Kubernetes",
            "Java",
            "JavaScript",
            "React",
            "Node.js",
            "Data Analysis",
            "Deep Learning"
        ]

        def contains_high_demand(skill_string):

            skill_string = skill_string.lower()

            for skill in high_demand:

                if skill.lower() in skill_string:
                    return 1

            return 0

        self.df["high_demand_skill"] = self.df["skills"].apply(
            contains_high_demand
        )

        print("Skill Features Added Successfully.")

        return self.df