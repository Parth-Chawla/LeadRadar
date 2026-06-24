import pandas as pd
from collections import Counter


class SkillsAnalysis:
    """
    Analyzes the skills present in the dataset.
    """

    def __init__(self, dataframe):
        self.df = dataframe

    def analyze(self):

        print("\nAnalyzing Skills...")

        counter = Counter()

        if "skills" not in self.df.columns:
            return pd.DataFrame()

        for skills in self.df["skills"].fillna(""):

            if skills == "":
                continue

            skill_list = [
                skill.strip()
                for skill in skills.split(",")
                if skill.strip()
            ]

            counter.update(skill_list)

        report = pd.DataFrame(
            counter.items(),
            columns=["skill", "count"]
        )

        report = report.sort_values(
            by="count",
            ascending=False
        ).reset_index(drop=True)

        print("Skills Analysis Completed.")

        return report