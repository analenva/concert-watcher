import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465


def build_message(concerts, sender, recipient):
    count = len(concerts)
    noun = "concert" if count == 1 else "concerts"

    sections = []
    for concert in concerts:
        sections.append(
            f"{', '.join(concert['bands'])}\n"
            f"Event: {concert['event']}\n"
            f"Date: {concert['date']}\n"
            f"Time: {concert['time']}\n"
            f"Venue: {concert['venue']}\n"
            f"Tickets: {concert['url']}"
        )

    message = EmailMessage()
    message["Subject"] = f"Concert Watcher: {count} {noun} in Sweden"
    message["From"] = sender
    message["To"] = recipient
    message.set_content("\n\n".join(sections))
    return message


def send_concert_email(concerts):
    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_APP_PASSWORD")
    if not sender or not password:
        raise RuntimeError(
            "EMAIL_ADDRESS or EMAIL_APP_PASSWORD is missing. "
            "Add them to the .env file in the project root."
        )

    # Without EMAIL_TO, the email goes to the same address it is sent from.
    recipient = os.getenv("EMAIL_TO") or sender
    message = build_message(concerts, sender, recipient)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30) as server:
        server.login(sender, password)
        server.send_message(message)
