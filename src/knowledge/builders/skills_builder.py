import pandas as pd
from pathlib import Path
from collections import Counter

from normalizer import TextNormalizer


class SkillsBuilder:

    def __init__(self, dataframe):

        self.df = dataframe

        self.output_folder = Path("dataset/dictionaries")

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def extract_column(self, column_name):

        skills = []

        if column_name not in self.df.columns:
            return skills

        for value in self.df[column_name].dropna():

            value = str(value)

            # Handle lists stored as strings
            value = value.replace("[", "")
            value = value.replace("]", "")
            value = value.replace("'", "")
            value = value.replace('"', "")

            separators = [",", ";", "|"]

            split_values = [value]

            for sep in separators:

                temp = []

                for item in split_values:
                    temp.extend(item.split(sep))

                split_values = temp

            for skill in split_values:

                skill = TextNormalizer.normalize(skill)

                if skill != "":
                    skills.append(skill)

        return skills

    def build(self):

        print("\nBuilding Skills Dictionary...")

        skills = []

        # LinkedIn Skills
        skills.extend(
            self.extract_column("skills")
        )

        # GitHub Languages
        skills.extend(
            self.extract_column("languages")
        )

        # GitHub Primary Language
        skills.extend(
            self.extract_column("primary_language")
        )

        counter = Counter(skills)

        dictionary = pd.DataFrame({

            "skill": list(counter.keys()),

            "frequency": list(counter.values())

        })

        dictionary = dictionary.sort_values(
            by="frequency",
            ascending=False
        )

        output_file = self.output_folder / "skills.csv"

        dictionary.to_csv(
            output_file,
            index=False
        )

        print(f"Unique Skills : {len(dictionary):,}")

        print(f"Saved -> {output_file}")