# discord-social-embed

A simple Discord bot that provides quick access to your social media links through a `/social` command.  
The bot uses **slash commands**, **embeds**, and **link buttons** to create a neat social profile message in your server.

---

## 🚀 Features
- `/social` → Shows your social links with buttons
- `/ping` → Test if the bot is alive
- Customizable **title**, **footer**, **status text**, and **embed color**
- Environment variable support (no sensitive data in code!)

---

## 📦 Requirements
- Python 3.9+
- [discord.py](https://github.com/Rapptz/discord.py)
- [python-dotenv](https://pypi.org/project/python-dotenv/) (optional, for `.env` file support)

Install dependencies:
```bash
pip install -U discord.py python-dotenv
