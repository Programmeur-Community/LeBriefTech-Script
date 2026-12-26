import os
import feedparser
from utils import clean_description

feed_url = os.getenv("FEED_URL")


def read_feed_rss() -> list:
  feed = feedparser.parse(feed_url)

  articles_to_send = []

  entries = feed["entries"]
  for entry in entries:
    title = entry["title"]
    clean_desc = clean_description(entry["description"])
    articles_to_send.append(f"Titre : {title}\nContenu : {clean_desc}")

  return articles_to_send
