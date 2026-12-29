# Currency Bot

A Telegram bot that shows several exchange rates at once, in the base currency you care about.

```
Official NBU rates in EUR

1 USD = 0.9368 EUR
1 GBP = 1.1982 EUR
1 NOK = 0.0943 EUR
```

**Status:** in progress. `/start` works and shows USD, GBP and NOK in EUR.

## How it works

The rates come from the public API of the National Bank of Ukraine: one request, no API key, 40 currencies. The bank gives every rate in hryvnia, so the bot converts through it:

```
USD in EUR = (UAH per USD) / (UAH per EUR)
```

These are official daily rates. A bank or an exchange office will offer a slightly different price.

| File | Purpose |
|---|---|
| `rates.py` | Requests the rates |
| `messages.py` | Converts them and builds the message text |
| `bot.py` | Telegram handlers |

## Run it

You need Python 3.12 and a bot token from [@BotFather](https://t.me/BotFather).

```bash
git clone https://github.com/ruslan-chornyi/currency-bot.git
cd currency-bot
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, put your token there and start the bot:

```bash
python bot.py
```

## Planned

- Choose currencies with buttons
- Choose the base currency and how currencies are shown (`USD`, `$` or `US dollar`)
- Cache the rates in Redis, and show the last known ones when the bank's API is down
- Tests and deployment
