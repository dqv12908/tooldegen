from telethon import TelegramClient, events
import asyncio

# Replace these with your own API credentials from my.telegram.org
api_id = 1234567
api_hash = 'your_api_hash_here'

# This 'session_name' can be any string; Telethon uses it to save your login session locally
session_name = 'auto_reply_session'

# Create the Telegram client
client = TelegramClient(session_name, api_id, api_hash)

@client.on(events.NewMessage(incoming=True))
async def handler(event):
    """
    This event handler is called whenever a new message arrives.
    We only want to auto-reply to private chats (DMs), so we check `event.is_private`.
    """
    # Check if the message is in a private chat (not a group or channel)
    if event.is_private:
        # You can customize your auto-reply message here
        auto_reply_message = "Hello! I will reply to you within the next 30 minutes."
        
        # Send the reply
        await event.reply(auto_reply_message)
        print(f"Auto-replied to user {event.sender_id}")

async def main():
    # Start the client
    await client.start()
    print("Client is running. Listening for new messages...")

    # Keep the script running forever
    await client.run_until_disconnected()

# Entry point for the script
if __name__ == '__main__':
    asyncio.run(main())
