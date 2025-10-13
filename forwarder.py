import os
import asyncio
from telethon import TelegramClient, events
from dotenv import load_dotenv

# Carica le variabili dal file .env
load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SOURCE_CHANNEL = int(os.getenv("SOURCE_CHANNEL"))
DEST_CHANNEL_RAW = os.getenv("DEST_CHANNEL")  # può essere ID o username

client = TelegramClient("forwarder_session", API_ID, API_HASH)

async def main():
    await client.start()
    print("✅ Bot avviato correttamente!")

    # Risolvi il canale di destinazione
    try:
        try:
            dest_id = int(DEST_CHANNEL_RAW)
            dest_entity = await client.get_entity(dest_id)
        except ValueError:
            dest_entity = await client.get_entity(DEST_CHANNEL_RAW)
        print(f"🎯 Canale di destinazione trovato: {getattr(dest_entity, 'title', dest_entity.id)}")
    except Exception as e:
        print(f"❌ Errore nel trovare il canale di destinazione: {e}")
        return

    print("🚀 In attesa di nuovi messaggi dal canale sorgente...")

    # Handler che ascolta SOLO il canale sorgente
    @client.on(events.NewMessage(chats=SOURCE_CHANNEL))
    async def handler(event):
        try:
            # Inoltra TUTTO il messaggio, testo o media
            await client.send_message(dest_entity, event.message)
            print(f"📩 Messaggio inoltrato: {event.message.id}")
        except Exception as e:
            print(f"⚠️ Errore durante l'inoltro: {e}")

    await client.run_until_disconnected()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot terminato manualmente.")
