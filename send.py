import os
import requests

token = os.environ["TELEGRAM_TOKEN"]
chat_id = os.environ["CHANNEL_ID"]

r = requests.post(
    f"https://api.telegram.org/bot{token}/sendMessage",
    data={"chat_id": chat_id, "text": "Tes bot XAU berhasil ✅"},
)
print(r.status_code, r.text)
