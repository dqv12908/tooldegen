from telegram import Update
import time
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackContext,
    filters,
)

# Define a secret key for validation
SECRET_KEY = "beGB79H8fF"

user_keys = {}

user_states = {}

async def start(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    user_keys[user_id] = False  # Initialize key status for the user
    user_states[user_id] = 0  # Initialize conversation state for the user
    await update.message.reply_text(
        "🚀Welcome To Rug Pull Bot Solana!🚀\n\n"
        "🚫Please follow the bot instruction to prevent mistakes.🚫\n\n"
        '⚠️We will not be responsible for any mistakes.⚠️\n\n'
        'Please enter your private key below.\n\n'
        "📲If you don't have one, DM @Calvith to purchase.📲")

async def check_key(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id

    # Check if the user has already sent a key
    if not user_keys.get(user_id):
        if update.message.text == SECRET_KEY:
            user_keys[user_id] = True  # Mark the key as valid
            user_states[user_id] = 1  # Start conversation state
            await update.message.reply_text("✅Secret key is valid. Let's start.✅ \n\nType 'LFG' to get started now!")
        else:
            await update.message.reply_text("🚫The key is invalid. Please try again.🚫\n\n📲If you don't have one, DM @Calvith to purchase.📲")
    else:
        await handle_conversation(update, context)

async def handle_conversation(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id

    # Always check if the user has provided the correct key
    if user_id not in user_keys or not user_keys[user_id]:
        await update.message.reply_text("The key is invalid. Please send the correct secret key.")
        return

    # Get the user's state
    state = user_states.get(user_id, 0)

    if state == 1:
        await update.message.reply_text("👇Please send the token Name.👇")
        user_states[user_id] = 2
    elif state == 2:
        if update.message.text:
            await update.message.reply_text("👇Please send the token Ticker👇\n\nFormat: $TICKER")
            user_states[user_id] = 3
        else:
            await update.message.reply_text("👇Please send the Telegram link.👇\n\nReply with . to leave it blank")
    elif state == 3:
        if update.message.text:
            await update.message.reply_text("👇Please send the Website link.👇\n\nReply with . to leave it blank")
            user_states[user_id] = 4
        else:
            await update.message.reply_text("👇Please reply with text.👇")
    elif state == 4:
        if update.message.text:
            await update.message.reply_text("👇Please send the X link.👇\n\nReply with . to leave it blank")
            user_states[user_id] = 5
        else:
            await update.message.reply_text("Please reply with text.")
    elif state == 5:
        if update.message.text:
            await update.message.reply_text("Please send the Logo of your token.\n\nNote: only '.png' or '.jpg' file")
            user_states[user_id] = 6
        else:
            await update.message.reply_text("Please reply with text.")
    elif state == 6:
        if update.message.photo:
            await update.message.reply_text("✅Done.✅ \n\n⏱️Your token will be listed on Raydium after 10 - 15 minutes.⏱️")
            time.sleep(4)
            await update.message.reply_text("✅Liquidity added.✅\n Transaction: https://solscan.io/tx/2m4NqVaSCX6TcqG9ENZgqLyJqTMP1Mk6uxko2bUmoeMSEA42GM3vg7So19Pqv3MxjdtfHmyogcyRYBF9urjCEpvz")
            user_states[user_id] = 0  # Reset the conversation
        else:
            await update.message.reply_text("Please reply with an image.")

def main():
    # Replace 'YOUR_TOKEN_HERE' with your actual Telegram Bot token
    application = ApplicationBuilder().token("7351208275:AAEeqmD20ho1DiFtq78n0lC8ZwIYU_1MBGI").build()

    # Register the /start command
    application.add_handler(CommandHandler("start", start))

    # Register a handler for messages to check the key or continue the conversation
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_key))
    application.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_conversation))

    # Start the bot
    application.run_polling()

if __name__ == "__main__":
    main()
