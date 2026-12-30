# rectex-discord-bot-template

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg) ![Rectex](https://img.shields.io/badge/by-Rectex-0B84D6.svg)

A clean discord.py starter bot: slash commands, simple levels, and a ticket button panel.

Built by [Rectex](https://rectex.org) — secure websites, automation, and dependable software.

## Features
- Slash commands with auto-sync
- Message levels saved to `levels.json`
- Ticket panel button creates a private channel
- Rectex blue embeds, `.env` token handling

> Never commit your real token. `.env` is gitignored.

## Install
```bash
git clone https://github.com/Rectex-LLC/rectex-discord-bot-template.git
cd rectex-discord-bot-template
pip install -r requirements.txt
cp .env.example .env   # paste your bot token
```

## Usage
```bash
python3 bot.py
# In Discord: /ping  /level  /ticket-panel (admin)
```

## License
MIT — see [LICENSE](LICENSE).
