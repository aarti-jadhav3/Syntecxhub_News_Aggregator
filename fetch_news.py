import requests

API_KEY = "fbd28aa67d574d4aaf8f88a24e829714"
URL = "https://newsapi.org/v2/everything"


def fetch_news(keyword=None, from_date=None):
    params = {
        "apiKey": API_KEY,
        "q": keyword,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 20
    }

    if from_date:
        params["from"] = from_date

    response = requests.get(URL, params=params)
    data = response.json()

    if data.get("status") != "ok":
        print("Error from NewsAPI:", data.get("message"))
        return []

    return data.get("articles", [])


    
