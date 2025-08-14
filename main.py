import disnake
from disnake.ext import commands
from cogs.lobbycommands import LobbyInteractionCommands
from cogs.gamecommands import GameInteractionCommands
from cogs.votecommands import VoteInteractionCommands

bot = commands.Bot(command_prefix='/', intents=disnake.Intents.all())


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

bot.add_cog(LobbyInteractionCommands(bot))
bot.add_cog(GameInteractionCommands(bot))
bot.add_cog(VoteInteractionCommands(bot))

bot.run('token')
