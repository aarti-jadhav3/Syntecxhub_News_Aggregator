# News Aggregator CLI  
**Syntecxhub Internship – Project 1**

## 📌 Project Overview
This is a Python-based Command Line Interface (CLI) application that collects news articles using the NewsAPI.  
The application allows users to fetch news by keyword, apply a date filter, store results locally, avoid duplicate entries, and export the data to a CSV file.

This project was developed as part of the Syntecxhub internship to understand API integration, CLI tools, data storage, and basic automation.

---

## 🛠️ Technologies Used
- Python
- NewsAPI
- requests
- argparse
- JSON
- CSV

---

## ⚙️ Features
- Fetch news articles using keyword search
- Apply date filter (from a specific date)
- Store news articles in JSON format
- Prevent duplicate news entries (deduplication)
- Export stored news data to CSV
- Command-line based usage

---

## 📂 Project Structure
Syntecxhub_News_Aggregator/
│
├── main.py
├── fetch_news.py
├── storage.py
├── export.py
├── news_data.json
├── news_data.csv
└── README.md

---

## ▶️ How to Run the Project

### Install required libraries
```bash
pip install requests

Fetch news by keyword
python main.py --keyword technology

Fetch news using keyword and date filter
python main.py --keyword technology --from-date 2025-12-10


Note: Free NewsAPI supports only recent articles (last ~30 days).

Export stored news to CSV
python main.py --export csv