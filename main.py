
import json
import os
import urllib.request
from html.parser import HTMLParser
from datetime import datetime, timezone, timedelta

URL = "https://devforum.roblox.com/c/updates/announcements/36.json"
PUBLISHED_FILE = "published.json"
UKRAINE_TZ = timezone(timedelta(hours=2))
DAILY_LIMIT = 5


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.parts.append(text)


def fetch(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "PuzikAI/1.0"}
    )
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def load_published():
    if not os.path.exists(PUBLISHED_FILE):
        return {"published": [], "daily": {}}

    try:
        with open(PUBLISHED_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        data = {}

    data.setdefault("published", [])
    data.setdefault("daily", {})
    return data


def save_published(data):
    with open(PUBLISHED_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    now = datetime.now(UKRAINE_TZ)
    today = now.strftime("%Y-%m-%d")

    memory = load_published()
    daily = memory["daily"]

    today_count = daily.get(today, 0)
    remaining = max(0, DAILY_LIMIT - today_count)

    print("🤖 PUZIK AI — РЕДАКЦІЯ ROBLOX")
    print("📅", now.strftime("%d.%m.%Y"))
    print(f"📰 Залишилося новин на сьогодні: {remaining}")

    if remaining == 0:
        print("Ліміт 5 новин на сьогодні вже використано.")
        return

    data = fetch(URL)
    topics = data.get("topic_list", {}).get("topics", [])

    published_ids = set(str(x) for x in memory["published"])
    count = 0

    for topic in topics:
        if count >= remaining:
            break

        title = topic.get("title", "")
        topic_id = topic.get("id")

        if not topic_id or title == "About the Announcements category":
            continue

        if str(topic_id) in published_ids:
            continue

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
            print("🔗 Джерело:", source)

            memory["published"].append(str(topic_id))
            count += 1

        except Exception as error:
            print("Не вдалося прочитати новину:", error)

    daily[today] = today_count + count
    memory["daily"] = daily

    save_published(memory)

    print("\n✅ Опрацьовано новин:", count)
    print("📊 Використано за день:", daily[today], "/", DAILY_LIMIT)


if __name__ == "__main__":
    main()

