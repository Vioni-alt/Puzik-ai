from datetime import datetime

BOT_NAME = "Puzik AI"

TOPICS = [
    "🎮 Roblox",
    "⭐ Brawl Stars",
    "🤖 Технології та ШІ",
    "🌍 Ігрові новини світу"
]

def create_post():
    today = datetime.now().strftime("%d.%m.%Y")

    print("🤖 PUZIK AI")
    print(f"📅 {today}")
    print("━━━━━━━━━━━━━━")

    for topic in TOPICS:
        print(f"\n{topic}")
        print("Готуємо цікаві новини!")

    print("\n💬 Слідкуйте за оновленнями!")

if __name__ == "__main__":
    create_post()
