#!/usr/bin/env python3
"""
Generate crypto-anniversaries.ics from events.json.

Usage:
    pip install icalendar
    python generate_ics.py
"""

import json
from datetime import date, timedelta
from pathlib import Path

try:
    from icalendar import Calendar, Event, vRecur
    from icalendar import vText, vDate
except ImportError:
    print("Error: icalendar not installed. Run: pip install icalendar")
    raise

BASE_YEAR = 2025
EVENTS_FILE = Path(__file__).parent / "events.json"
OUTPUT_FILE = Path(__file__).parent / "crypto-anniversaries.ics"

CATEGORY_EMOJI = {
    "Exchange": "🏦",
    "Person": "👤",
    "Milestone": "🪙",
}


def load_events():
    with open(EVENTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def build_calendar(events):
    cal = Calendar()
    cal.add("prodid", "-//Crypto Anniversary Calendar//EN")
    cal.add("version", "2.0")
    cal.add("calscale", "GREGORIAN")
    cal.add("method", "PUBLISH")
    cal.add("x-wr-calname", "Crypto Anniversaries")
    cal.add("x-wr-caldesc", "CEX founding dates and crypto key figure anniversaries")

    for i, ev in enumerate(events):
        vevent = Event()
        start = date(BASE_YEAR, ev["month"], ev["day"])
        end = start + timedelta(days=1)

        emoji = CATEGORY_EMOJI.get(ev["category"], "")
        vevent.add("summary", f"{emoji} [{ev['category']}] {ev['name']}")
        vevent.add("dtstart", vDate(start))
        vevent.add("dtend", vDate(end))
        vevent.add("description", f"{ev['detail']}\nFounded/Born: {ev['year']}")
        vevent.add("rrule", {"FREQ": ["YEARLY"]})
        vevent.add("transp", "TRANSPARENT")
        vevent["uid"] = f"crypto-ann-{ev['month']:02d}-{ev['day']:02d}-{i}@cryptocalendar.local"

        cal.add_component(vevent)

    return cal


def main():
    events = load_events()
    print(f"Loaded {len(events)} events from {EVENTS_FILE}")

    cal = build_calendar(events)

    with open(OUTPUT_FILE, "wb") as f:
        f.write(cal.to_ical())

    print(f"Written to {OUTPUT_FILE}")
    print("Import this file into Google Calendar, Apple Calendar, or Outlook.")


if __name__ == "__main__":
    main()
