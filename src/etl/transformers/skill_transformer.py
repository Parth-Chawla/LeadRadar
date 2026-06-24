from pathlib import Path
import pandas as pd


class SkillTransformer:
    """
    Handles merging job skills into the master dataset.
    """

    def __init__(self, datasets):
        self.datasets = datasets

    def merge(self):

        print("\nMerging Skills...")

        master = self.datasets["master"]
        job_skills = self.datasets["job_skills"]

        # Load the skill dictionary
        dictionary_path = Path(
            "dataset/dictionaries/skills_dictionary.csv"
        )

        skill_dictionary = pd.read_csv(dictionary_path)

        # Replace abbreviations with full names
        job_skills = job_skills.merge(
            skill_dictionary,
            on="skill_abr",
            how="left"
        )

        # If an abbreviation isn't found in the dictionary,
        # keep the abbreviation itself
        job_skills["skill_name"] = job_skills["skill_name"].fillna(
            job_skills["skill_abr"]
        )

        # Group skills by job_id
        grouped_skills = (
            job_skills
            .groupby("job_id")["skill_name"]
            .apply(lambda x: ", ".join(sorted(set(x))))
            .reset_index()
        )

        grouped_skills.rename(
            columns={"skill_name": "skills"},
            inplace=True
        )

        # Merge into master dataset
        master = master.merge(
            grouped_skills,
            on="job_id",
            how="left"
        )

        master["skills"] = master["skills"].fillna("")

        self.datasets["master"] = master

        print(f"Master Dataset Shape : {master.shape}")

        return self.datasets