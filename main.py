import json
import urllib.request
from datetime import datetime

URL = "https://devforum.roblox.com/c/updates/announcements/36.json"

def get_news():
    request = urllib.request.Request(
        URL,
        headers={"User-Agent": "PuzikAI/1.0"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        data = json.loads(response.read().decode("utf-8"))

    topics = data.get("topic_list", {}).get("topics", [])

    print("🤖 PUZIK AI — НОВИНИ ROBLOX")
    print("📅", datetime.now().strftime("%d.%m.%Y"))
    print("━━━━━━━━━━━━━━━━━━")

    for topic in topics[:5]:
        title = topic.get("title", "Без заголовка")
        slug = topic.get("slug", "")
        topic_id = topic.get("id", "")
        link = f"https://devforum.roblox.com/t/{slug}/{topic_id}"

        post = f"""
🎮 НОВИНИ ROBLOX

📰 {title}

🔎 Детальніше читайте в офіційному джерелі:
{link}

🤖 PUZIK AI | Ігрові новини
━━━━━━━━━━━━━━━━━━
"""
        print(post)

if __name__ == "__main__":
    try:
        get_news()
    except Exception as error:
        print("Помилка:", error)
