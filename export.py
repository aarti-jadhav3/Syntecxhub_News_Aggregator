import json
import csv

def export_to_csv():
    # Step 1: Read JSON file
    with open("news_data.json", "r", encoding="utf-8") as f:
        articles = json.load(f)

    if not articles:
        print("No news data found to export.")
        return

    # Step 2: Create CSV file
    with open("news_data.csv", "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["title", "source", "publishedAt", "url"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()

        for article in articles:
            writer.writerow({
                "title": article.get("title"),
                "source": article.get("source", {}).get("name"),
                "publishedAt": article.get("publishedAt"),
                "url": article.get("url")
            })

    print("News exported successfully to news_data.csv")
