"""A free day, fully booked by anxiety."""

import os

CALENDAR_NOTE = "My calendar says 'free day' tomorrow, so naturally I've scheduled worrying about it from nine to five."


def check_schedule(text):
    if not text.startswith("My calendar"):
        raise ValueError("the joke must open on the calendar")
    if "nine to five" not in text:
        raise ValueError("the workday hours went missing")
    if len(text) > 140:
        raise ValueError("too long for a one-liner")
    if text.count("'") != 3:
        raise ValueError("expected quotes around free day plus the apostrophe in I've")


def main():
    check_schedule(CALENDAR_NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(CALENDAR_NOTE)


if __name__ == "__main__":
    main()
