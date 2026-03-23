from graph.workflow import build_graph
from config import NEWS_URLS


def main():
    graph = build_graph()

    print("=== Defense Research Intelligence System ===\n")

    
    print("Phase 1: Gathering news and indexing data...\n")
    state = {
        "urls": NEWS_URLS,
        "raw_docs": [],
        "db_updated": False,
        "user_query": "",
        "final_response": "",
        "sources": [],
        "mode": "ingest"
    }

    graph.invoke(state)
    print("\nKnowledge base is ready!\n")

    
    print("Phase 2: Chat mode. Type 'quit' to exit.\n")
    print("-" * 40)

    while True:
        query = input("\nYou: ").strip()

        if not query:
            continue

        if query.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        state = {
            "urls": [],
            "raw_docs": [],
            "db_updated": False,
            "user_query": query,
            "final_response": "",
            "sources": [],
            "mode": "chat"
        }

        result = graph.invoke(state)

        print(f"\nAssistant: {result['final_response']}")

        if result.get("sources"):
            print(f"\nSources: {', '.join(result['sources'])}")

        print("-" * 40)


if __name__ == "__main__":
    main()
