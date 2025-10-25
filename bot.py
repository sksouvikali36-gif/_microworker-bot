import requests
import time

# === Replace with your own details ===
BOT_TOKEN = "8486282711:AAEWXsEfMp7z81LMDrBp1R5Cr_R48J4_1d4"
CHAT_ID = "7209834444"
# =====================================

# Function to send message to Telegram
def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    try:
        response = requests.post(url, data=data)
        if response.status_code != 200:
            print("Failed to send message:", response.text)
        else:
            print("Message sent successfully!")
    except Exception as e:
        print("Error:", e)

# === Example logic: monitor a website or text change ===
def check_update():
    # Here you can add your own checking logic.
    # For testing, we just send a message every 60 seconds.
    send_telegram_message("✅ Bot is running properly!")

# === Run loop ===
while True:
    check_update()
    time.sleep(60)  # wait 60 seconds before sending again
