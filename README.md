# STAR-HIGH-BOT

A Telegram bot that asks users to join the configured channels and verifies membership when they tap **I've Joined — Verify**.

## Requirements

- Python 3.10+
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- The bot must be an administrator in every channel it verifies, with permission to view members.

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Set the `BOT_TOKEN` environment variable. Do not put the token in source code or commit it to GitHub.

3. In `bot.py`, replace the three placeholder numeric channel IDs with the real Telegram chat IDs for the corresponding private channels. Keep the public channel ID as `@AR1SHUULOST0FSKILL` if that is the intended channel.

4. Make sure the invite links and channel IDs refer to the same channels.

5. Run:

   ```bash
   python bot.py
   ```

## Important

- The current private-channel IDs in `bot.py` are placeholders. Membership verification will not work until they are replaced with the actual IDs.
- Add the bot as an administrator to all four channels. Otherwise Telegram may reject membership lookups.
- Never share your bot token publicly. If it has been exposed, revoke it with @BotFather and create a new one.
- The bot currently uses long polling; keep its hosting process running for it to respond.

## GitHub deployment secrets

If you deploy through a hosting provider or GitHub Actions, store the token as a secret named `BOT_TOKEN`, not as a committed file.
