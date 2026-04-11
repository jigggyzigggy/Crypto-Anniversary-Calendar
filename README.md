# 🪙 Crypto Anniversary Calendar

A curated calendar of **30 key dates** in crypto history — exchange founding anniversaries, key figure birthdays, and milestone events — all set to repeat yearly.

## 📅 What's Included

| Category | Count | Description |
|----------|-------|-------------|
| 🏦 Exchanges | 18 | CEX founding / launch dates |
| 👤 People | 7 | Key figure birthdays |
| 🪙 Milestones | 5 | Historic crypto events |

## 🗓️ All Events

| Date | Category | Event |
|------|----------|-------|
| Jan 3 | Milestone | Bitcoin genesis block (2009) |
| Jan 9 | Exchange | bitFlyer founded (2014) |
| Jan 15 | Exchange | Poloniex founded (2014) |
| Jan 20 | Exchange | KuCoin founded (2017) |
| Jan 25 | Person | Brian Armstrong birthday (1983) |
| Jan 31 | Person | Vitalik Buterin birthday (1994) |
| Feb 3 | Person | Changpeng Zhao (CZ) birthday (1977) |
| Feb 14 | Exchange | Kraken founded (2011) |
| Mar 5 | Exchange | MEXC Global founded (2018) |
| Mar 25 | Exchange | Bitstamp founded (2011) |
| Apr 5 | Person | Satoshi Nakamoto birthday (symbolic) |
| Apr 22 | Exchange | Gate.io founded (2013) |
| May 1 | Exchange | OKX founded (2017) |
| May 10 | Person | Anatoly Yakovenko birthday (1981) |
| May 22 | Milestone | Bitcoin Pizza Day (2010) |
| Jun 3 | Exchange | Crypto.com founded (2016) |
| Jun 20 | Exchange | Coinbase founded (2012) |
| Jul 14 | Exchange | Binance launched (2017) |
| Jul 30 | Person | Justin Sun birthday (1990) |
| Aug 1 | Exchange | Bybit founded (2018) |
| Aug 3 | Person | Gracy Chen birthday (1987) |
| Sep 14 | Exchange | Kraken trading opens (2013) |
| Sep 18 | Exchange | Bitget founded (2018) |
| Oct 31 | Milestone | Bitcoin whitepaper day (2008) |
| Nov 1 | Exchange | CEX.IO founded (2013) |
| Nov 3 | Exchange | Gemini founded (2014) |
| Nov 9 | Milestone | Bitcoin whitepaper anniversary (2008) |
| Dec 1 | Exchange | Huobi founded (2013) |
| Dec 13 | Milestone | Satoshi's last forum post (2010) |

## 📥 How to Import

### Option 1 — ICS File (Recommended, yearly recurrence built in)
1. Download `crypto-anniversaries.ics`
2. Go to [calendar.google.com](https://calendar.google.com) on desktop
3. Click ⚙️ → **Settings** → **Import & export** → **Import**
4. Select the `.ics` file → click **Import**
5. All 30 events appear with automatic yearly recurrence ✅

### Option 2 — CSV File
1. Download `crypto-anniversaries.csv`
2. Follow steps 2–4 above but select the `.csv` file
3. Note: CSV does not support automatic yearly recurrence — set each event to repeat manually

## 📂 Files

```
crypto-anniversary-calendar/
├── README.md                   ← You are here
├── crypto-anniversaries.ics    ← Import into any calendar app (yearly recurrence)
├── crypto-anniversaries.csv    ← Google Calendar CSV format
├── events.json                 ← All events as structured JSON
└── generate_ics.py             ← Python script to regenerate the ICS file
```

## 🛠️ Regenerate the ICS File

```bash
pip install icalendar
python generate_ics.py
```

This will regenerate `crypto-anniversaries.ics` from `events.json`.

## 📜 License

MIT — free to use, share, and modify.
