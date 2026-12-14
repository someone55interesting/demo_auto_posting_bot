# Telegram Auto-posting Demo

An aiogram demo that previews a post and presents example menus for scheduling and Excel import.

For the FastAPI webhook, install `requirements.txt`, set `BOT_TOKEN` and `TELEGRAM_WEBHOOK_SECRET`, and run `uvicorn server:app --port 10000`. Register the HTTPS URL with Telegram using the same `secret_token`. For polling, set `BOT_TOKEN` and run `python bot.py` with the webhook disabled.
