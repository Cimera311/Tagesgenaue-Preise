"""Aktualisiert die Preislisten für das heutige Datum in Berliner Zeit."""

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fill_price_lists import process_date


def main():
    try:
        now = datetime.now(ZoneInfo("Europe/Berlin"))
    except ZoneInfoNotFoundError:
        now = datetime.now().astimezone()

    date_iso = now.strftime("%Y-%m-%d")
    time_berlin = now.strftime("%H:%M")
    print(f"Aktualisiere heutige Preise für {date_iso} ({time_berlin}) …")
    process_date(date_iso, overwrite_existing=True, time_berlin=time_berlin)
    print("Fertig.")


if __name__ == "__main__":
    main()