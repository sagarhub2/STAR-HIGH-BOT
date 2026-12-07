
import os
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

CHANNELS = [
    {
        "name": "Channel 1",
        "link": "https://t.me/+uGnNEi9Pk5A2ZjFl",
        "id": -1000000000001
    },
    {
        "name": "Channel 5",
        "link": "https://t.me/+x8xK2HM5OQUwOWU1",
        "id": -1000000000002
    },
    {
        "name": "AR1SHUULOST0FSKILL",
        "link": "https://t.me/AR1SHUULOST0FSKILL",
        "id": "@AR1SHUULOST0FSKILL"
    },
    {
        "name": "Channel 4",
        "link": "https://t.me/+QbvhO2YVz1A0YWFl",
        "id": -1000000000003
    }
]


def keyboard():
    buttons = []

    for channel in CHANNELS:
        buttons.append([
            InlineKeyboardButton(
                channel["name"],
                url=channel["link"]
            )
        ])

    buttons.append([
        InlineKeyboardButton(
            "I've Joined — Verify",
            callback_data="verify"
        )
    ])

    return InlineKeyboardMarkup(buttons)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⭐ STAR HIGH PROMO ⭐\n\n"
        "Please join all 4 channels below first,\n"
        "then tap I've Joined — Verify:",
        reply_markup=keyboard()
    )


async def verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    not_joined = []

    for channel in CHANNELS:
        try:
            member = await context.bot.get_chat_member(
                chat_id=channel["id"],
                user_id=user_id
            )

            if member.status not in ["member", "administrator", "creator"]:
                not_joined.append(channel["name"])

        except Exception:
            not_joined.append(channel["name"])

    if not_joined:
        await query.message.reply_text(
            "❌ Please join all channels first:\n"
            + "\n".join(not_joined),
            reply_markup=keyboard()
        )
    else:
        await query.message.reply_text(
            "✅ Verification Successful!\n\n"
            "Welcome to STAR HIGH PROMO ⭐"
        )


def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(verify, pattern="^verify$"))

    app.run_polling()


if __name__ == "__main__":
    main()
  
