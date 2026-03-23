import requests
from bs4 import BeautifulSoup
from config import NEWS_URLS


def gatherer_agent(state: dict) -> dict:
    urls = state.get("urls", NEWS_URLS)
    collected_docs = []

    for url in urls:
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, timeout=10, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")

            text = " ".join([p.get_text() for p in soup.find_all("p")])

            if len(text.strip()) > 200:
                collected_docs.append({
                    "source": url,
                    "content": text[:4000],
                    "type": "news"
                })
                print(f"[Gatherer] Scraped: {url}")

        except Exception as e:
            print(f"[Gatherer] Error on {url}: {e}")

    state["raw_docs"] = state.get("raw_docs", []) + collected_docs
    return state
