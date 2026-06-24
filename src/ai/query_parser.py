import re


class QueryParser:

    def __init__(self, resources):

        self.skills = set(
            resources["skills"].iloc[:, 0]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        self.companies = set(
            resources["companies"].iloc[:, 0]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        self.locations = set(
            resources["locations"].iloc[:, 0]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        self.industries = set(
            resources["industries"].iloc[:, 0]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        self.technologies = set(
            resources["technologies"].iloc[:, 0]
            .astype(str)
            .str.lower()
            .str.strip()
        )

    # -----------------------------------------------------

    def parse(self, query):

        query = query.lower().strip()

        tokens = re.findall(r"[a-zA-Z0-9+#.]+", query)

        parsed = {

            "original_query": query,

            "tokens": tokens,

            "intent": "search",

            "entity_type": None,

            "source": None,

            "skills": [],

            "companies": [],

            "locations": [],

            "industries": [],

            "technologies": []

        }

        # -------------------------------------------------
        # Intent Detection
        # -------------------------------------------------

        if any(word in tokens for word in ["recommend", "suggest"]):

            parsed["intent"] = "recommend"

        elif any(word in tokens for word in ["find", "search", "show"]):

            parsed["intent"] = "search"

        # -------------------------------------------------
        # Entity Detection
        # -------------------------------------------------

        if any(word in tokens for word in ["job", "jobs"]):

            parsed["entity_type"] = "Job"

        elif any(word in tokens for word in ["repo", "repository", "repositories"]):

            parsed["entity_type"] = "Repository"

        elif any(word in tokens for word in ["developer", "developers"]):

            parsed["entity_type"] = "Developer"

        # -------------------------------------------------
        # Source Detection
        # -------------------------------------------------

        if "github" in tokens:

            parsed["source"] = "GitHub"

        elif "linkedin" in tokens:

            parsed["source"] = "LinkedIn"

        elif "stackoverflow" in tokens:

            parsed["source"] = "StackOverflow"

        # -------------------------------------------------
        # Knowledge Layer Matching
        # -------------------------------------------------

        for token in tokens:

            if token in self.skills:
                parsed["skills"].append(token)

            if token in self.companies:
                parsed["companies"].append(token)

            if token in self.locations:
                parsed["locations"].append(token)

            if token in self.industries:
                parsed["industries"].append(token)

            if token in self.technologies:
                parsed["technologies"].append(token)

        # -------------------------------------------------
        # Debug Output
        # -------------------------------------------------

        print("\n" + "=" * 70)
        print("QUERY UNDERSTANDING")
        print("=" * 70)

        print(f"Intent       : {parsed['intent']}")
        print(f"Entity       : {parsed['entity_type']}")
        print(f"Source       : {parsed['source']}")
        print(f"Skills       : {parsed['skills']}")
        print(f"Companies    : {parsed['companies']}")
        print(f"Locations    : {parsed['locations']}")
        print(f"Industries   : {parsed['industries']}")
        print(f"Technologies : {parsed['technologies']}")

        return parsed