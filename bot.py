#!/usr/bin/env python3
"""Rectex Discord bot starter: ping, help embed, simple levels, ticket button.
Set DISCORD_TOKEN in .env (never commit it)."""
import os, json, pathlib
import discord
from discord import app_commands
from discord.ext import commands
try:
    from dotenv import load_dotenv; load_dotenv()
except ImportError: pass
DATA=pathlib.Path("levels.json")
levels=json.loads(DATA.read_text()) if DATA.exists() else {}
intents=discord.Intents.default(); intents.message_content=True; intents.members=True
bot=commands.Bot(command_prefix="!", intents=intents)
BLUE=discord.Color(0x0B84D6)
def save(): DATA.write_text(json.dumps(levels))
@bot.event
async def on_ready():
    await bot.tree.sync(); print(f"Logged in as {bot.user}")
@bot.event
async def on_message(message):
    if message.author.bot: return
    uid=str(message.author.id); levels[uid]=levels.get(uid,0)+1; save()
    await bot.process_commands(message)
@bot.tree.command(name="ping",description="Check bot latency")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"Pong! {round(bot.latency*1000)}ms")
@bot.tree.command(name="level",description="Show your message level")
async def level(interaction: discord.Interaction):
    xp=levels.get(str(interaction.user.id),0)
    embed=discord.Embed(title="Your level",color=BLUE)
    embed.add_field(name="Messages",value=str(xp)); embed.add_field(name="Level",value=str(xp//50+1))
    await interaction.response.send_message(embed=embed)
class TicketView(discord.ui.View):
    def __init__(self): super().__init__(timeout=None)
    @discord.ui.button(label="Open a ticket",style=discord.ButtonStyle.primary,custom_id="ticket_open")
    async def open_ticket(self,interaction:discord.Interaction,button:discord.ui.Button):
        overwrites={interaction.guild.default_role:discord.PermissionOverwrite(read_messages=False),
                    interaction.user:discord.PermissionOverwrite(read_messages=True,send_messages=True),
                    interaction.guild.me:discord.PermissionOverwrite(read_messages=True,send_messages=True)}
        ch=await interaction.guild.create_text_channel(f"ticket-{interaction.user.name}",overwrites=overwrites)
        await ch.send(f"{interaction.user.mention} thanks for opening a ticket — staff will be with you shortly.")
        await interaction.response.send_message(f"Ticket created: {ch.mention}",ephemeral=True)
@bot.tree.command(name="ticket-panel",description="Post the ticket panel (admin)")
@app_commands.checks.has_permissions(administrator=True)
async def ticket_panel(interaction:discord.Interaction):
    embed=discord.Embed(title="Support",description="Need help? Open a ticket.",color=BLUE)
    await interaction.channel.send(embed=embed,view=TicketView())
    await interaction.response.send_message("Panel posted.",ephemeral=True)
if __name__=="__main__":
    token=os.environ.get("DISCORD_TOKEN")
    if not token: raise SystemExit("Set DISCORD_TOKEN in .env first (see .env.example)")
    bot.run(token)
