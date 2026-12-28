from datetime import datetime

BOT_NAME = "Puzik AI"

TOPICS = [
    "Roblox",
    "Brawl Stars",
    "Технології та ШІ",
    "Ігрові новини світу"
]

def start():
    print("🤖 Puzik AI запущено!")
    print("Теми новин:")

    for topic in TOPICS:
        print("📰", topic)

if __name__ == "__main__":
    start()
