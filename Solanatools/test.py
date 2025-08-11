import time
import sqlite3
from apscheduler.schedulers.background import BackgroundScheduler
from solana.rpc.api import Client
import telebot
import pytz
from pytz import timezone
from solana.publickey import PublicKey
# ===== CONFIGURATION =====




# Solana RPC Endpoint
RPC_ENDPOINT = "https://winter-weathered-butterfly.solana-mainnet.quiknode.pro/b2e77026687036231c837ceff9862dfe5530d05f"  # Replace with your RPC endpoint
client = Client(RPC_ENDPOINT)

# Wallets to Monitor
WALLETS = ['2CXbN6nuTTb4vCrtYM89SfQHMMKGPAW4mvFe6Ht4Yo6z',
 '2cqm3UDc7dh3EkkKeuQWDSdDBHuBY55W8ynHxy5ga3d2',
 '2RssnB7hcrnBEx55hXMKT1E7gN27g9ecQFbbCc5Zjajq',
 'DjNjRmjMBso49J7sfJKH1rSS8pEvBMJk6ABFX7tNABWH',
 'ApRnQN2HkbCn7W2WWiT2FEKvuKJp9LugRyAE1a9Hdz1',
 'DKgvpfttzmJqZXdavDwTxwSVkajibjzJnN2FA99dyciK',
 '9K18MstUaXmSFSBoa9qDTqWTnYhTZqdgEhuKRTVRgh6g',
 'FEYmfSL4B3Hhk5BzyEJNpHRiwAoMvzdNe2oa1UTKmbYT',
 'HLv6yCEpgjQV9PcKsvJpem8ESyULTyh9HjHn9CtqSek1',
 '6LChaYRYtEYjLEHhzo4HdEmgNwu2aia8CM8VhR9wn6n7',
 'CRVidEDtEUTYZisCxBZkpELzhQc9eauMLR3FWg74tReL',
 'FNay34Y1YJ634DHyzgQPTHgqojAirbLKp3uPHTRDwCBn',
 'Eu6nL44QXXvfGC6CKqDeaZDaLEpYVUBPeNFLnKXSFU6s',
 'BrNoqdHUCcv9yTncnZeSjSov8kqhpmzv1nAiPbq1M95H',
 'BnhsbnNZfV7xi52M5PVe9spBsv4KR3Bt565sevuojrhd',
 'CRBYGyfcRSiwcpUr4qxbVeR7MDNb32mkhxxzFAN7iinS',
 '9kf7oyNPHZB7TWcZZRewFMFwGNDKSEZKSSumMdaRYiuv',
 '73LnJ7G9ffBDjEBGgJDdgvLUhD5APLonKrNiHsKDCw5B',
 'HKFNFiWkFEorQL6qRbjapFbN6t1uGJXrCmeUsYFquABU',
 'HdxkiXqeN6qpK2YbG51W23QSWj3Yygc1eEk2zwmKJExp',
 '2QMXjBufQprAfEutzh4gMWRuMp1impcjk5BLpfYEHAsb',
 'CNudZYFgpbT26fidsiNrWfHeGTBMMeVWqruZXsEkcUPc',
 'DfMxre4cKmvogbLrPigxmibVTTQDuzjdXojWzjCXXhzj',
 '9UWZFoiCHeYRLmzmDJhdMrP7wgrTw7DMSpPiT2eHgJHe',
 'DNfuF1L62WWyW3pNakVkyGGFzVVhj4Yr52jSmdTyeBHm',
 'HUpPyLU8KWisCAr3mzWy2FKT6uuxQ2qGgJQxyTpDoes5',
 'EfbbhahGNuhqEraRZXrwETfsaKxScngEttdQixWAW4WE',
 'DfMxre4cKmvogbLrPigxmibVTTQDuzjdXojWzjCXXhzj',
 'BrNoqdHUCcv9yTncnZeSjSov8kqhpmzv1nAiPbq1M95H',
 'CRVidEDtEUTYZisCxBZkpELzhQc9eauMLR3FWg74tReL',
 '6LChaYRYtEYjLEHhzo4HdEmgNwu2aia8CM8VhR9wn6n7',
 'ApRnQN2HkbCn7W2WWiT2FEKvuKJp9LugRyAE1a9Hdz1',
 '2CXbN6nuTTb4vCrtYM89SfQHMMKGPAW4mvFe6Ht4Yo6z',
 'AbcX4XBm7DJ3i9p29i6sU8WLmiW4FWY5tiwB9D6UBbcE',
 '7SDs3PjT2mswKQ7Zo4FTucn9gJdtuW4jaacPA65BseHS',
 '3kebnKw7cPdSkLRfiMEALyZJGZ4wdiSRvmoN4rD1yPzV',
 '6Qs6joB349h7zu1z9xRgPgMSmpBYLDQb2wtAecY4LysH',
 '8rvAsDKeAcEjEkiZMug9k8v1y8mW6gQQiMobd89Uy7qR',
 '7Dt5oUpxHWuKH8bCTXDLz2j3JyxA7jEmtzqCG6pnh96X',
 'DNfuF1L62WWyW3pNakVkyGGFzVVhj4Yr52jSmdTyeBHm',
 '7VBTpiiEjkwRbRGHJFUz6o5fWuhPFtAmy8JGhNqwHNnn',
 'FosuWbmFari6Q24V7CiPfXr3FMmAPrAcHaacbgqp9M2W',
 '3kebnKw7cPdSkLRfiMEALyZJGZ4wdiSRvmoN4rD1yPzV',
 'DsqRyTUh1R37asYcVf1KdX4CNnz5DKEFmnXvgT4NfTPE',
 '7ABz8qEFZTHPkovMDsmQkm64DZWN5wRtU7LEtD2ShkQ6',
 '5B52w1ZW9tuwUduueP5J7HXz5AcGfruGoX6YoAudvyxG',
 'FEYmfSL4B3Hhk5BzyEJNpHRiwAoMvzdNe2oa1UTKmbYT',
 '78PjYqo3TtKZ2fa84yR117FeqXEmHdasZP2acQZqVSWj',
 '9Vk7pkBZ9KFJmzaPzNYjGedyz8qoKMQtnYyYi2AehNMT',
 '7i7vHEv87bs135DuoJVKe9c7abentawA5ydfWcWc8iY2',
 'D2wBctC1K2mEtA17i8ZfdEubkiksiAH2j8F7ri3ec71V',
 'ExKCuoAzJCgCVjU3CvNoL8vVrdESTWkx3ubj6rQXwQM4',
 'DKgvpfttzmJqZXdavDwTxwSVkajibjzJnN2FA99dyciK',
 'DfMxre4cKmvogbLrPigxmibVTTQDuzjdXojWzjCXXhzj',
 'EcJWNtETrzdbj8s2dXpaE4Tu4r7fxALD6TNw9H8S6ksz',
 '8zXFGVEaMKWcAqgvMkw478ZEjRTC3nBt7qm1r4bbcZJj',
 '2xWsixbXgxKWhU2XhDWSKZ5SckEGqBumzjc1QwHPaFvS',
 '9e3vgA72GjaJnpJXYqvFHBUmq7PRmdrbs4Ao4wbuqHNP',
 '56AWUc3YxuGJT6ogH1PKNXV2HTses1kx51KoYKbb7FH3',
 '2fgUSSpZFi8PjyhbrETSeLutJpFsuCfWsk2H6gb3Reye',
 'FRoZPnzUeBvGMtyxee73qDe53abUZh5zrC4zWZLPcTSu',
 '7S6sYtxrKWmtT2aHrxRrQTBzAfBuAWZ9PKJNpJRPXSuM',
 'FaQQATa15TpZRqbVSCs7VYtFq5rUp9e6zw5zSzdpfPYJ']

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = "8037015650:AAGnsYR9-SBfL0iR182_SQaicB44kkrwE00"  # Replace with your Telegram Bot Token
CHAT_ID = "6588583809"  # Replace with your Telegram Chat ID
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# ===== DATABASE SETUP =====
db = sqlite3.connect("transactions.db", check_same_thread=False)
cursor = db.cursor()

# Create a table for storing token purchases
cursor.execute("""
    CREATE TABLE IF NOT EXISTS token_buys (
        token_address TEXT,
        wallet_address TEXT,
        timestamp INTEGER
    )
""")
db.commit()

# ===== HELPER FUNCTIONS =====

def fetch_wallet_transactions(wallet_address, limit=10):
    """Fetch recent transactions for a wallet."""
    try:
        # Convert the wallet address (string) into a PublicKey object
        wallet_pubkey = PublicKey(wallet_address)

        # Get transaction signatures for the wallet
        response = client.get_signatures_for_address(wallet_pubkey, limit=limit)

        # Access the result field from the response object
        signatures = response.value  # `.value` contains the list of signatures
        transactions = []
        
        if signatures:
            for sig in signatures:
                # Fetch transaction details using the signature
                tx_details = client.get_transaction(sig.signature, encoding="jsonParsed")
                if tx_details and tx_details.value:  # `.value` contains transaction details
                    transactions.append(tx_details.value)
        return transactions

    except Exception as e:
        print(f"Error fetching transactions for {wallet_address}: {e}")
        return []

def is_token_transfer(transaction):
    """Check if a transaction involves an SPL token transfer."""
    if not transaction or "transaction" not in transaction:
        return False
    try:
        for instruction in transaction['transaction']['message']['instructions']:
            if instruction['programIdIndex'] == 3:  # Token program ID is usually at index 3
                return True
    except Exception as e:
        print(f"Error checking token transfer: {e}")
    return False

def extract_token_address(transaction):
    """Extract the token contract address from the transaction."""
    try:
        if "transaction" in transaction:
            return transaction['transaction']['message']['accountKeys'][0]
    except Exception as e:
        print(f"Error extracting token address: {e}")
    return None

def log_token_purchase(wallet, token_address):
    """Log a token purchase in the database."""
    try:
        timestamp = int(time.time())
        cursor.execute(
            "INSERT INTO token_buys (wallet_address, token_address, timestamp) VALUES (?, ?, ?)",
            (wallet, token_address, timestamp)
        )
        db.commit()
    except Exception as e:
        print(f"Error logging token purchase: {e}")

def get_recent_popular_tokens(hours=1):
    """Get tokens bought by multiple wallets in the last hour."""
    try:
        cutoff_time = int(time.time()) - (hours * 3600)
        cursor.execute("""
            SELECT token_address, COUNT(DISTINCT wallet_address) as wallet_count
            FROM token_buys
            WHERE timestamp > ?
            GROUP BY token_address
            HAVING COUNT(DISTINCT wallet_address) > 1
        """, (cutoff_time,))
        return cursor.fetchall()
    except Exception as e:
        print(f"Error fetching popular tokens: {e}")
        return []

def wipe_token_log():
    """Wipe the token log from the database."""
    try:
        cursor.execute("DELETE FROM token_buys")
        db.commit()
        print("Token log wiped.")
    except Exception as e:
        print(f"Error wiping token log: {e}")

def send_alert_to_telegram(tokens):
    """Send token alerts to Telegram."""
    try:
        for token in tokens:
            message = f"🚨 Token Alert!\nToken Contract Address: {token[0]}\nBought by {token[1]} wallets in the last hour."
            bot.send_message(CHAT_ID, message)
    except Exception as e:
        print(f"Error sending alert to Telegram: {e}")

# ===== MAIN LOGIC =====

def track_wallets_and_alert():
    """Main tracking function."""
    print("Checking wallets for token transactions...")
    for wallet in WALLETS:
        transactions = fetch_wallet_transactions(wallet)
        for tx in transactions:
            if is_token_transfer(tx):
                token_address = extract_token_address(tx)
                if token_address:
                    log_token_purchase(wallet, token_address)
    
    # Get popular tokens and send alerts
    popular_tokens = get_recent_popular_tokens()
    if popular_tokens:
        send_alert_to_telegram(popular_tokens)

# ===== SCHEDULER SETUP =====

# Define the timezone for scheduling
TIMEZONE = timezone("UTC")  # Replace "UTC" with your desired timezone

# Initialize the scheduler
scheduler = BackgroundScheduler()

# Schedule wallet tracking every hour
scheduler.add_job(track_wallets_and_alert, "interval", hours=1, timezone=TIMEZONE)

# Schedule token log wiping every 4 hours
scheduler.add_job(wipe_token_log, "interval", hours=4, timezone=TIMEZONE)

# Start the scheduler
scheduler.start()

# ===== RUN THE BOT =====
if __name__ == "__main__":
    try:
        print("Starting the Solana Wallet Tracker Bot...")
        track_wallets_and_alert()  # Run the first check immediately
        while True:
            time.sleep(1)  # Keep the bot running
    except KeyboardInterrupt:
        print("Stopping the bot...")
        scheduler.shutdown()