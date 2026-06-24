import pandas as pd


class SearchEngine:

    def __init__(self, resources):

        self.dataset = resources["dataset"]

    # --------------------------------------------------------

    def search(self, parsed_query):

        print("\nSearching...")

        df = self.dataset.copy()

        # ---------------------------------------------
        # Source Filter
        # ---------------------------------------------

        if parsed_query["source"]:

            df = df[
                df["source"] == parsed_query["source"]
            ]

        # ---------------------------------------------
        # Entity Filter
        # ---------------------------------------------

        if parsed_query["entity_type"]:

            df = df[
                df["entity_type"] == parsed_query["entity_type"]
            ]

        # ---------------------------------------------
        # Skill Filter
        # ---------------------------------------------

        for skill in parsed_query["skills"]:

            df = df[
                df["skills"]
                .astype(str)
                .str.contains(
                    skill,
                    case=False,
                    na=False
                )
            ]

        # ---------------------------------------------
        # Company Filter
        # ---------------------------------------------

        for company in parsed_query["companies"]:

            df = df[
                df["company"]
                .astype(str)
                .str.contains(
                    company,
                    case=False,
                    na=False
                )
            ]

        # ---------------------------------------------
        # Location Filter
        # ---------------------------------------------

        for location in parsed_query["locations"]:

            df = df[
                df["location"]
                .astype(str)
                .str.contains(
                    location,
                    case=False,
                    na=False
                )
            ]

        # ---------------------------------------------
        # Industry Filter
        # ---------------------------------------------

        for industry in parsed_query["industries"]:

            df = df[
                df["industry"]
                .astype(str)
                .str.contains(
                    industry,
                    case=False,
                    na=False
                )
            ]

        # ---------------------------------------------
        # Technology Filter
        # ---------------------------------------------

        for technology in parsed_query["technologies"]:

            df = df[
                df["skills"]
                .astype(str)
                .str.contains(
                    technology,
                    case=False,
                    na=False
                )
            ]

        # ---------------------------------------------
        # Intelligent Fallback
        # ---------------------------------------------

        if len(df) == len(self.dataset):

            print("No structured entities detected.")
            print("Using intelligent keyword search...")

            tokens = parsed_query["tokens"]

            mask = pd.Series(False, index=df.index)

            columns = [

                "title",

                "company",

                "location",

                "industry",

                "skills",

                "description"

            ]

            for column in columns:

                if column not in df.columns:

                    continue

                column_mask = pd.Series(False, index=df.index)

                for token in tokens:

                    column_mask |= df[column].astype(str).str.contains(
                        token,
                        case=False,
                        na=False
                    )

                mask |= column_mask

            df = df[mask]

        print(f"\nResults Found : {len(df):,}")

        return df