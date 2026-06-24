from loader import AILoader
from query_parser import QueryParser
from search_engine import SearchEngine
from ranker import Ranker
from recommender import Recommender


def main():

    print("=" * 70)
    print("LEADRADAR AI SEARCH ENGINE")
    print("=" * 70)

    # -------------------------------------------------
    # Load Resources
    # -------------------------------------------------

    loader = AILoader()
    resources = loader.load()

    # -------------------------------------------------
    # Initialize Components
    # -------------------------------------------------

    parser = QueryParser(resources)
    engine = SearchEngine(resources)
    ranker = Ranker()
    recommender = Recommender()

    # -------------------------------------------------
    # Interactive Search Loop
    # -------------------------------------------------

    while True:

        print("\n" + "=" * 70)

        query = input("Enter your search query (type 'exit' to quit): ")

        if query.lower() == "exit":
            print("\nExiting LeadRadar AI Search Engine...")
            break

        parsed_query = parser.parse(query)

        results = engine.search(parsed_query)

        ranked_results = ranker.score(
            results,
            parsed_query
        )

        recommender.recommend(
            ranked_results,
            top_n=10
        )


if __name__ == "__main__":
    main()