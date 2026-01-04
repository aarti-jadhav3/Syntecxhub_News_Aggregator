from export import export_to_csv
import argparse
from datetime import datetime, timedelta
from fetch_news import fetch_news
from storage import save_news

parser = argparse.ArgumentParser(description="News Aggregator CLI")
parser.add_argument("--export", choices=["csv"], help="Export news data")
parser.add_argument("--source", help="News source")
parser.add_argument("--keyword", help="Keyword search")
parser.add_argument(
    "--from-date",
    help="Fetch news from this date (YYYY-MM-DD)"
)

args = parser.parse_args()

if args.from_date:
    try:
        user_date = datetime.strptime(args.from_date, "%Y-%m-%d")
        max_allowed_date = datetime.utcnow() - timedelta(days=30)

        if user_date < max_allowed_date:
            print("Error: Free NewsAPI allows only recent articles (last ~30 days).")
            exit()
    except ValueError:
        print("Error: Date format must be YYYY-MM-DD.")
        exit()

if args.export == "csv":
    export_to_csv()
else:
    articles = fetch_news(args.keyword, args.from_date)
    print(f"Fetched {len(articles)} articles from API.")
    save_news(articles)
    print(f"{len(articles)} news articles saved.")