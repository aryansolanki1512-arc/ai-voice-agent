from twilio.rest import Client
import os

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

def send_sms(to: str, message: str):
    if not ACCOUNT_SID or not AUTH_TOKEN or not FROM_NUMBER or not to:
        print("⚠️ SMS skipped (Twilio credentials missing)")
        return

    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    client.messages.create(
        body=message,
        from_=FROM_NUMBER,
        to=to
    )
