import json
import urllib.request
from datetime import datetime

URL = "https://devforum.roblox.com/c/updates/announcements/36.json"

def get_news():
    print("🤖 PUZIK AI — ROBLOX NEWS")
    print("━━━━━━━━━━━━━━━━━━━━")

    request = urllib.request.Request(
        URL,
        headers={"User-Agent": "PuzikAI/1.0"}
    )

    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            data = json.loads(response.read().decode("utf-8"))

        topics = data.get("topic_list", {}).get("topics", [])

        if not topics:
            print("Нових оголошень поки немає.")
            return

        for topic in topics[:8]:
            title = topic.get("title", "Без заголовка")
            slug = topic.get("slug", "")
            topic_id = topic.get("id", "")

            link = f"https://devforum.roblox.com/t/{slug}/{topic_id}"

            print("\n📰", title)
            print("🔗", link)

    except Exception as error:
        print("Помилка отримання новин:", error)

if __name__ == "__main__":
    get_news()
