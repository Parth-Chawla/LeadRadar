import pandas as pd


class ExperienceTransformer:

    def __init__(self, dataframe):

        self.df = dataframe.copy()

    # --------------------------------------------------

    def experience_level(self, value):

        try:

            if value == "Unknown":
                return "Unknown"

            value = str(value)

            if value == "Less than 1 year":
                years = 0

            elif value == "More than 50 years":
                years = 50

            else:
                years = float(value)

        except:
            return "Unknown"

        if years < 2:
            return "Beginner"

        elif years < 5:
            return "Junior"

        elif years < 10:
            return "Mid"

        elif years < 15:
            return "Senior"

        else:
            return "Expert"

    # --------------------------------------------------

    def salary_band(self, salary):

        try:

            salary = float(salary)

        except:
            return "Unknown"

        if salary == 0:
            return "Unknown"

        elif salary < 50000:
            return "Low"

        elif salary < 100000:
            return "Medium"

        elif salary < 200000:
            return "High"

        else:
            return "Very High"

    # --------------------------------------------------

    def developer_profile(self, devtype):

        if pd.isna(devtype):
            return "Unknown"

        devtype = str(devtype).lower()

        if "data" in devtype:
            return "Data"

        elif "backend" in devtype:
            return "Backend"

        elif "front" in devtype:
            return "Frontend"

        elif "full" in devtype:
            return "Full Stack"

        elif "mobile" in devtype:
            return "Mobile"

        elif "devops" in devtype:
            return "DevOps"

        elif "embedded" in devtype:
            return "Embedded"

        elif "security" in devtype:
            return "Security"

        elif "engineering manager" in devtype:
            return "Management"

        elif "designer" in devtype:
            return "Designer"

        elif "scientist" in devtype:
            return "Data Science"

        else:
            return "Other"

    # --------------------------------------------------

    def transform(self):

        print("\nCreating Experience Features...")

        self.df["experience_level"] = self.df[
            "years_professional"
        ].apply(
            self.experience_level
        )

        self.df["salary_band"] = self.df[
            "salary"
        ].apply(
            self.salary_band
        )

        self.df["developer_profile"] = self.df[
            "developer_type"
        ].apply(
            self.developer_profile
        )

        print("Experience Features Completed.")

        return self.df