import discord, os, logging, asyncio, random
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
# ==== INTENTS =====
intents = discord.Intents.default()
intents.message_content = True

# ==== CLIENT =====
bot = commands.Bot(command_prefix='!',intents=intents)

# ==== COMMANDS =====

# basic hello command
@bot.tree.command(name = "hello", description = "Greets the user")
async def hello(interaction: discord.Interaction):
	await interaction.response.send_message(f"Hello, {interaction.user.mention}. My name is Angela, pleased to meet you.")

# flip a coin
@bot.tree.command(name="coinflip", description="Flips a coin")
async def coinflip(interaction: discord.Interaction):
	sides = ["heads", "tails"]
	await interaction.response.send_message(f"The coin landed on {random.choice(sides)}.")

# fetch avatar
@bot.tree.command(name = "avatar", description = "Displays the selected user's avatar")
@app_commands.describe(
	user = "The user to target"
	)
async def greet(interaction: discord.Interaction, user: discord.Member):
	await interaction.response.send_message(user.display_avatar.url)

# ==== EVENTS =====
@bot.event
async def on_ready():
	print(f"Successfully logged in as {bot.user}")
	
	try:
		synced = await bot.tree.sync()
		print(f"Synced {len(synced)} commands")
		
	except Exception as e:
		print(e)
		
	print("Bot is now online.\n--------------")
	
@bot.event
async def on_message(message):
	if message.author == bot.user:
		return # ignore messages from self
		
# ==== MAIN =====
def main():
	try:
		bot_token = os.getenv("bot_token")
		bot.run(bot_token)
		
		if not bot_token:
			print("Error: No Discord token found. Please set the the token environment variable")
			
	except Exception as error:
		print(f"An error occurred: {error}.")
			
if __name__ == "__main__":
	main()
else:
	print("Please run the bot directly")