NEWS_URLS = [
    # Defense & DRDO
    "https://www.defensenews.com",
    "https://timesofindia.indiatimes.com/topic/drdo",
    "https://thewire.in/tag/drdo",
    "https://www.isro.gov.in/media.html",

    # Science & Technology
    "https://techcrunch.com",
    "https://www.technologyreview.com",
    "https://www.sciencedaily.com",
    "https://news.ycombinator.com",

    # AI & Research
    "https://venturebeat.com/category/ai",
    "https://www.wired.com/category/science",

    # Indian News
    "https://indianexpress.com/section/technology",
    "https://www.ndtv.com/science",
    "https://timesofindia.indiatimes.com/technology",

    # Space & Aerospace
    "https://www.space.com/news",
    "https://spacenews.com",
]

PDF_FOLDER = "./data/pdfs"

CHUNK_SIZE = 512
CHUNK_OVERLAP = 50
TOP_K_RESULTS = 4

LLM_MODEL = "llama-3.1-8b-instant"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

REFRESH_INTERVAL_MINUTES = 30
