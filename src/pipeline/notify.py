import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from src.api.ticketmaster import get_events
from src.notifications.email_sender import send_concert_email
from src.pipeline.search import find_favorite_concerts
from src.storage.sent_events import load_sent_ids, save_sent_ids


def main():
    concerts = find_favorite_concerts(get_events())

    sent_ids = load_sent_ids()
    new_concerts = [concert for concert in concerts if concert["id"] not in sent_ids]

    if not new_concerts:
        print("No new favorite concerts found, so no email was sent.")
        return

    send_concert_email(new_concerts)

    # Save only after the email is sent, so a failed email is retried next time.
    sent_ids.update(concert["id"] for concert in new_concerts)
    save_sent_ids(sent_ids)
    print(f"Email sent with {len(new_concerts)} new concert(s).")


if __name__ == "__main__":
    main()
