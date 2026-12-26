import os
import requests
from bs4 import BeautifulSoup

webhook_url: str | None = os.getenv("DISCORD_WEBHOOK_URL")


def clean_description(content) -> str:
  if not content:
    return ""
  
  soup = BeautifulSoup(content, "html.parser")
  return soup.get_text(separator=" ", strip=True)


def send_message(msg: str) -> requests.Response | None:
  """
  Cette fonction envoie directement un message dans un salon Discord.
  """
  if not msg or not webhook_url:
    return None
  
  content = msg.strip()
  requests.post(
    url=webhook_url,
    headers={"Content-Type": "application/json"},
    json={"content": content}
  )
