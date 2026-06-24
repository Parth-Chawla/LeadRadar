import pandas as pd


class Ranker:

    def __init__(self):
        pass

    # ---------------------------------------------------------

    def score(self, dataframe, parsed_query):

        print("\nRanking Results...")

        if dataframe.empty:

            dataframe["score"] = []

            return dataframe

        df = dataframe.copy()

        df["score"] = 0.0

        # -------------------------------------------------
        # Exact Title Match (Highest Priority)
        # -------------------------------------------------

        for token in parsed_query["tokens"]:

            mask = df["title"].astype(str).str.contains(
                token,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 10

        # -------------------------------------------------
        # Skill Match
        # -------------------------------------------------

        for skill in parsed_query["skills"]:

            mask = df["skills"].astype(str).str.contains(
                skill,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 8

        # -------------------------------------------------
        # Technology Match
        # -------------------------------------------------

        for tech in parsed_query["technologies"]:

            mask = df["skills"].astype(str).str.contains(
                tech,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 7

        # -------------------------------------------------
        # Company Match
        # -------------------------------------------------

        for company in parsed_query["companies"]:

            mask = df["company"].astype(str).str.contains(
                company,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 6

        # -------------------------------------------------
        # Location Match
        # -------------------------------------------------

        for location in parsed_query["locations"]:

            mask = df["location"].astype(str).str.contains(
                location,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 5

        # -------------------------------------------------
        # Industry Match
        # -------------------------------------------------

        for industry in parsed_query["industries"]:

            mask = df["industry"].astype(str).str.contains(
                industry,
                case=False,
                na=False
            )

            df.loc[mask, "score"] += 4

        # -------------------------------------------------
        # GitHub Popularity Bonus
        # -------------------------------------------------

        if "popularity_score" in df.columns:

            popularity = pd.to_numeric(
                df["popularity_score"],
                errors="coerce"
            ).fillna(0)

            df["score"] += popularity / 100

        # -------------------------------------------------
        # GitHub Activity Bonus
        # -------------------------------------------------

        if "activity_score" in df.columns:

            activity = pd.to_numeric(
                df["activity_score"],
                errors="coerce"
            ).fillna(0)

            df["score"] += activity / 100

        # -------------------------------------------------
        # Exact Phrase Bonus
        # -------------------------------------------------

        query = " ".join(parsed_query["tokens"])

        mask = df["title"].astype(str).str.contains(
            query,
            case=False,
            na=False
        )

        df.loc[mask, "score"] += 15

        # -------------------------------------------------
        # Sort
        # -------------------------------------------------

        df = df.sort_values(

            by="score",

            ascending=False

        )

        print("Ranking Complete.")

        return df.reset_index(drop=True)