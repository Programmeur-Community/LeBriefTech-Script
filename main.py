import time
from summary import generate_summary
from feed import read_feed_rss
from utils import send_message

max_length = 1900

def main():
  try:
    all_articles = read_feed_rss()
    summary = generate_summary(all_articles)

    if not summary:
      return

    # On envoie directement le résumé si sa longueur est <= à la longueur maximale
    if len(summary) <= max_length:
      send_message(summary)
      return

    # Si le résumé dépasse la longueur maximale, on fait un découpage par ligne
    lines = summary.split("\n")
    current_chunk = ""
    for line in lines:
      if len(current_chunk) + len(line) + 1 > max_length:
        send_message(current_chunk)
        time.sleep(1)
        current_chunk = line + "\n"
      else:
        current_chunk += line + "\n"

    # On envoie le dernier morceau restant s'il existe
    if current_chunk.strip():
      send_message(current_chunk)

  except Exception as e:
    print(f"Une erreur s'est produite : {e}")


if __name__ == "__main__":
  main()
