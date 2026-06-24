class Recommender:

    def __init__(self):
        pass

    def recommend(self, dataframe, top_n=10):

        print("\n" + "=" * 70)
        print("TOP RECOMMENDATIONS")
        print("=" * 70)

        if dataframe.empty:

            print("\nNo matching results found.")
            return dataframe

        recommendations = dataframe.head(top_n)

        for index, (_, row) in enumerate(recommendations.iterrows(), start=1):

            print("\n" + "-" * 70)

            print(f"{index}.")
            print(f"Title      : {row.get('title', 'N/A')}")
            print(f"Company    : {row.get('company', 'N/A')}")
            print(f"Location   : {row.get('location', 'N/A')}")
            print(f"Industry   : {row.get('industry', 'N/A')}")
            print(f"Source     : {row.get('source', 'N/A')}")
            print(f"Score      : {round(float(row.get('score', 0)), 2)}")

        print("\n" + "=" * 70)

        return recommendations