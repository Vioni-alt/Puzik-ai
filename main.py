import urllib.request
import xml.etree.ElementTree as ET

RSS_URL = "https://blog.roblox.com/feed/"

def get_roblox_news():
    print("🤖 PUZIK AI — ROBLOX NEWS")
    print("━━━━━━━━━━━━━━━━━━")

    try:
        request = urllib.request.Request(
            RSS_URL,
            headers={"User-Agent": "PuzikAI/1.0"}
        )

        with urllib.request.urlopen(request, timeout=15) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)
        items = root.findall(".//item")

        if not items:
            print("Новин поки немає.")
            return

        for item in items[:5]:
            title = item.findtext("title", "Без заголовка")
            link = item.findtext("link", "")

            print("\n📰", title)
            print("🔗", link)

    except Exception as error:
        print("Не вдалося отримати новини:", error)

if __name__ == "__main__":
    get_roblox_news()
