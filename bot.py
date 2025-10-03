import os
import logging
import discord
from discord import app_commands

# ==== CONFIG VIA ENV ====
# Create a .env (or set system env vars) with:
# DISCORD_TOKEN, GUILD_ID, TITLE, LINKS_JSON, EMBED_COLOR, FOOTER_TEXT, SET_STATUS_TEXT

TOKEN = os.getenv("DISCORD_TOKEN", "PASTE_YOUR_TOKEN_HERE")  # never commit a real token
GUILD_ID_STR = os.getenv("GUILD_ID", "000000000000000000")   # keep as string; cast to int below

TITLE = os.getenv("TITLE", "Your Social Media")
FOOTER_TEXT = os.getenv("FOOTER_TEXT", "Follow & support 💙")
SET_STATUS_TEXT = os.getenv("SET_STATUS_TEXT", "/social")
EMBED_COLOR = int(os.getenv("EMBED_COLOR", "0x58A6FF"), 16)  # hex string like 0x58A6FF

# LINKS as simple tuples here; you can also switch to JSON if you prefer.
# Safe placeholder links; replace in your .env (or keep these generic).
LINKS = [
    ("Instagram", "https://instagram.com/your_handle"),
    ("YouTube",   "https://www.youtube.com/@your_channel"),
    ("Kick",      "https://kick.com/your_handle"),
    ("Donate",    "https://example.com/donate"),
]

# ======== LOGGING ========
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-7s %(name)s %(message)s"
)

# ========= UI =========
class SocialView(discord.ui.View):
    """A persistent view with link buttons (one for each link above)."""
    def __init__(self):
        super().__init__(timeout=None)
        for label, url in LINKS:
            self.add_item(discord.ui.Button(label=label, url=url, style=discord.ButtonStyle.link))

def make_embed() -> discord.Embed:
    """Create the social media embed."""
    embed = discord.Embed(title=TITLE, color=EMBED_COLOR)
    for label, url in LINKS:
        embed.add_field(name=label, value=url, inline=False)
    embed.set_footer(text=FOOTER_TEXT)
    return embed

# ========= BOT =========
class Bot(discord.Client):
    def __init__(self):
        intents = discord.Intents.none()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        """Register slash commands and set presence on startup."""
        try:
            guild_id_int = int(GUILD_ID_STR)
        except ValueError:
            raise SystemExit("❌ Invalid GUILD_ID. Set a numeric ID in your environment variables.")

        guild = discord.Object(id=guild_id_int)

        @self.tree.command(name="social", description="Show our social media links.", guild=guild)
        async def social(interaction: discord.Interaction):
            await interaction.response.send_message(embed=make_embed(), view=SocialView(), ephemeral=False)

        @self.tree.command(name="ping", description="Check if the bot is alive.", guild=guild)
        async def ping(interaction: discord.Interaction):
            await interaction.response.send_message("pong")

        synced = await self.tree.sync(guild=guild)
        logging.info("Synced %d command(s) to guild %s", len(synced), guild_id_int)

        try:
            await self.change_presence(activity=discord.Game(name=SET_STATUS_TEXT))
        except Exception as e:
            logging.warning("Could not set presence: %s", e)

    async def on_ready(self):
        logging.info("Logged in as %s (%s)", self.user, self.user.id)

if __name__ == "__main__":
    if not TOKEN or TOKEN == "PASTE_YOUR_TOKEN_HERE":
        raise SystemExit("❌ Please set DISCORD_TOKEN in your environment variables or .env.")
    Bot().run(TOKEN)
