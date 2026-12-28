
import json
import urllib.request
from html.parser import HTMLParser
from datetime import datetime

URL = "https://devforum.roblox.com/c/updates/announcements/36.json"

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data.strip())

def fetch(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "PuzikAI/1.0"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))

def main():
    data = fetch(URL)
    topics = data.get("topic_list", {}).get("topics", [])

    print("🤖 PUZIK AI — РЕДАКЦІЯ ROBLOX")
    print("📅", datetime.now().strftime("%d.%m.%Y"))

    count = 0

    for topic in topics:
        if count >= 5:
            break

        title = topic.get("title", "")
        if title == "About the Announcements category":
            continue

        topic_id = topic.get("id")
        link = f"https://devforum.roblox.com/t/{topic_id}.json"

        try:
            article = fetch(link)
            posts = article.get("post_stream", {}).get("posts", [])

            if not posts:
                continue

            parser = TextExtractor()
            parser.feed(posts[0].get("cooked", ""))

            body = " ".join(parser.parts)
            source = f"https://devforum.roblox.com/t/{topic_id}"

            print("\n" + "=" * 35)
            print("📰", title)
            print("📖 ТЕКСТ НОВИНИ:")
            print(body[:3000])
            print("\n🔗 Джерело:", source)

            count += 1

        except Exception as error:
            print("Не вдалося прочитати новину:", error)

if __name__ == "__main__":
    main()
