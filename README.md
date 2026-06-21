# BMW Sentiment Tracker

A Python pipeline that collects public commentary about BMW, scores its sentiment, and visualises the trend in an interactive dashboard. Built to turn unstructured text into a quantified, decision-ready signal — the kind of "voice of the customer" tracking a brand or product team would use to spot shifts in perception early.

> **Live demo:** [add your Streamlit URL here]

---

## What it does

The project runs as a three-stage pipeline:

1. **Collect** (`scraper.py`) — gathers raw text mentioning BMW from [your source, e.g. Reddit / news headlines / Twitter/X / YouTube comments].
2. **Analyse** (`analyzer.py`) — cleans the text and assigns a sentiment score to each item using [your method, e.g. VADER / TextBlob / a Hugging Face transformer], classifying each mention as positive, neutral or negative.
3. **Visualise** (`app.py`) — a [Streamlit] dashboard showing sentiment distribution, trends over time, and representative sample comments.

## Why I built it

[1–2 honest sentences: what you wanted to learn or show. For example: "I wanted to build an end-to-end NLP pipeline — from raw scraping through to a deployed dashboard — rather than just running sentiment analysis in a notebook. BMW was a convenient, data-rich subject."]

## Tech stack

- **Language:** Python
- **Scraping:** [e.g. requests / praw / snscrape / BeautifulSoup]
- **Sentiment / NLP:** [e.g. VADER, TextBlob, Hugging Face transformers]
- **Data handling:** pandas
- **Dashboard:** [Streamlit]
- **Visualisation:** [Plotly / Matplotlib]

## Project structure

```
BMW-Sentiment-Tracker/
├── scraper.py         # Collects raw text data about BMW
├── analyzer.py        # Cleans text and computes sentiment scores
├── app.py             # Streamlit dashboard (entry point)
├── data/              # Collected / processed data
├── requirements.txt   # Python dependencies
└── .gitignore
```

## Getting started

```bash
# 1. Clone the repo
git clone https://github.com/kaiffarooqui970/BMW-Sentiment-Tracker.git
cd BMW-Sentiment-Tracker

# 2. (Recommended) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) collect fresh data
python scraper.py

# 5. Run the dashboard
streamlit run app.py
```

[If the scraper needs an API key or credentials, say so here — e.g. "Set your Reddit API credentials in a `.env` file before running `scraper.py`."]

## How it works

- **Data collection** — [one line on what `scraper.py` pulls and roughly how much].
- **Sentiment scoring** — [one line: e.g. "Each comment is scored on a −1 to +1 compound scale and bucketed into positive / neutral / negative."]
- **Dashboard** — [one line on what the user sees and can filter by].

## Possible improvements

- [e.g. schedule the scraper to run daily and store history]
- [e.g. add aspect-based sentiment — separating views on price, design, reliability]
- [e.g. compare BMW against competitor brands]

## About

Built by **Kaif Ahmed Farooqui** — MSc Data Science student, Lancaster University Leipzig.
[LinkedIn](https://www.linkedin.com/in/kaif-ahmed-farooqui/) · [GitHub](https://github.com/kaiffarooqui970)

*This is a personal learning project and is not affiliated with or endorsed by BMW.*
