import os
import asyncio
from telethon import TelegramClient, events
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SOURCE_CHANNEL = int(os.getenv("SOURCE_CHANNEL"))
DEST_CHANNEL_RAW = os.getenv("DEST_CHANNEL")

client = TelegramClient("forwarder_session", API_ID, API_HASH)

async def start_forwarder():
    await client.start()
    print("✅ Bot forwarder avviato correttamente!")

    src = await client.get_entity(SOURCE_CHANNEL)
    try:
        dest_id = int(DEST_CHANNEL_RAW)
        dest = await client.get_entity(dest_id)
    except ValueError:
        dest = await client.get_entity(DEST_CHANNEL_RAW)

    print(f"📡 Copiando da: {getattr(src, 'title', src.id)}")
    print(f"🎯 Inoltrando verso: {getattr(dest, 'title', dest.id)}")
    print("🚀 In attesa di nuovi messaggi...")

    @client.on(events.NewMessage(chats=SOURCE_CHANNEL))
    async def handler(event):
        try:
            await client.forward_messages(dest, event.message)
            print(f"📩 Inoltrato messaggio ID {event.message.id}")
        except Exception as e:
            print(f"⚠️ Errore durante l'inoltro: {e}")

    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(start_forwarder())
