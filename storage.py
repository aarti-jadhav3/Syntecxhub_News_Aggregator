import json
import os

FILE = "news_data.json"

def save_news(articles):
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            old_data = json.load(f)
    else:
        old_data = []

    # Deduplication
    existing_titles = {a["title"] for a in old_data}
    new_articles = [a for a in articles if a["title"] not in existing_titles]

    old_data.extend(new_articles)

    with open(FILE, "w") as f:
        json.dump(old_data, f, indent=4)
