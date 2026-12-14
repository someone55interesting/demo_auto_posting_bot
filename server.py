import os
from secrets import compare_digest
from fastapi import FastAPI, HTTPException, Request
from aiogram import Bot, Dispatcher
from aiogram.types import Update
from aiogram.enums import ParseMode

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_SECRET = os.environ["TELEGRAM_WEBHOOK_SECRET"]
if not WEBHOOK_SECRET:
    raise RuntimeError("TELEGRAM_WEBHOOK_SECRET must be set")

bot = Bot(token=TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher()

# Импортируем наши маршруты
from handlers.post_demo import router as post_router
from handlers.scheduler_demo import router as scheduler_router
from handlers.excel_demo import router as excel_router
from handlers.settings_demo import router as settings_router
from handlers.info import router as info_router

dp.include_router(post_router)
dp.include_router(scheduler_router)
dp.include_router(excel_router)
dp.include_router(settings_router)
dp.include_router(info_router)

app = FastAPI()

# ДОБАВЬ ЭТОТ КОД - для health check от Render
@app.get("/")
async def health_check():
    return {"status": "ok", "bot": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/")
async def webhook(request: Request):
    supplied = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
    if not compare_digest(supplied.encode(), WEBHOOK_SECRET.encode()):
        raise HTTPException(status_code=403, detail="Invalid webhook secret")
    data = await request.json()
    update = Update(**data)
    await dp.feed_update(bot, update)
    return {"status": "ok"}

@app.on_event("startup")
async def on_startup():
    print("BOT STARTED")
