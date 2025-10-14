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

async def start_forwarder():
    await client.start()
    print("✅ Bot forwarder avviato correttamente!")

    # Risolvi i canali
    try:
        # Sorgente
        source_entity = await client.get_entity(SOURCE_CHANNEL)
        print(f"📡 Copiando messaggi da: {getattr(source_entity, 'title', source_entity.id)}")

        # Destinazione
        try:
            dest_id = int(DEST_CHANNEL_RAW)
            dest_entity = await client.get_entity(dest_id)
        except ValueError:
            dest_entity = await client.get_entity(DEST_CHANNEL_RAW)
        print(f"🎯 Inoltrando verso: {getattr(dest_entity, 'title', dest_entity.id)}")
    except Exception as e:
        print(f"❌ Errore nel trovare i canali: {e}")
        return

    print("🚀 In attesa di nuovi messaggi...")

    # Handler: inoltra solo i messaggi dal canale sorgente
    @client.on(events.NewMessage(chats=SOURCE_CHANNEL))
    async def handler(event):
        try:
            await client.send_message(dest_entity, event.message)
            print(f"📩 Inoltrato messaggio ID {event.message.id}")
        except Exception as e:
            print(f"⚠️ Errore durante l'inoltro: {e}")

    await client.run_until_disconnected()


async def keep_alive():
    """Tenta di tenere il bot sempre attivo anche dopo errori temporanei."""
    while True:
        try:
            await start_forwarder()
        except Exception as e:
            print(f"💥 Errore imprevisto: {e}")
            print("♻️ Riavvio del bot tra 10 secondi...")
            await asyncio.sleep(10)


if __name__ == "__main__":
    try:
        asyncio.run(keep_alive())
    except KeyboardInterrupt:
        print("\n🛑 Bot terminato manualmente.")
