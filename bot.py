import asyncio
import json
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

BOT_TOKEN = "8642960225:AAH_kzo-ocdsqZMoOPvul5QMZlz0aS-9Lm4"
WEBAPP_URL = "https://user20121.github.io/neon-quiz/"  # 🔴 O'z hosting manzilingizni qo'ying!

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

referrals = {}


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    args = message.text.split()
    referrer_id = None

    if len(args) > 1 and args[1].startswith("ref_"):
        referrer_id = args[1].replace("ref_", "")
        referrals[message.from_user.id] = referrer_id

    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="🎮 NEON QUIZ NI OCHISH",
            web_app=WebAppInfo(url=f"{WEBAPP_URL}?ref={message.from_user.id}")
        )],
        [InlineKeyboardButton(
            text="📤 Do'stingizni Taklif Qiling",
            switch_inline_query=f"NEON QUIZ ga qo'shiling! {WEBAPP_URL}?ref={message.from_user.id}"
        )]
    ])

    await message.answer(
        "✨ *NEON QUIZ BOT* ✨\n\n"
        "🎯 Bilimingizni sinab ko'ring!\n"
        "⚡ Neon effektli testlar\n"
        "⭐ Do'stingizni taklif qiling va PREMIUM savol oling!\n\n"
        "👇 *QUIZ NI OCHISH UCHUN TUGMAGA BOSING* 👇",
        reply_markup=keyboard,
        parse_mode="Markdown"
    )

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "📖 *NEON QUIZ YORDAM* 📖\n\n"
        "1️⃣ Quiz ni ochish uchun tugmani bosing\n"
        "2️⃣ Fan va qiyinlik darajasini tanlang\n"
        "3️⃣ Savollarga javob bering\n"
        "4️⃣ Natijangizni ko'ring\n\n"
        "⭐ *Premium tizim:*\n"
        "Do'stingizga linkni yuboring, u qo'shilganda siz PREMIUM savol olasiz!\n\n"
        "🎮 *Ball tizimi:*\n"
        "Easy → 1 ball | Medium → 2 ball | Hard → 3 ball",
        parse_mode="Markdown"
    )


async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())