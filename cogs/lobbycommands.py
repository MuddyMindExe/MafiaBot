import disnake
from disnake.ext import commands
from views import LobbyButtons
import mafia

lobby_interaction_obj = mafia.AsyncLobbyInteraction()
lobby_invitation_messages = {}


class LobbyInteractionCommands(commands.Cog):
    @commands.slash_command(name='создать_лобби', description='создать лобби игры Мафия')
    async def start_mafia_lobby(
            self, interaction: disnake.ApplicationCommandInteraction,
            time: bool = commands.Param(name='время_суток', description='выберите время', choices=[
                disnake.OptionChoice(name='день', value=True), disnake.OptionChoice(name='ночь', value=False)]),
            mafia_amt: int = commands.Param(name='минимум_мафии', description='минимальное кол-во мафии для старта'),
            doc_amt: int = commands.Param(name='минимум_врачей', description='минимальное кол-во врачей для старта'),
            sherif_amt: int = commands.Param(name='минимум_шерифов',
                                             description='минимальное кол-во шерифов для старта')):
        host_id = interaction.author.id
        await lobby_interaction_obj.start(host_id, time, mafia_amt, doc_amt, sherif_amt)
        embed = disnake.Embed(title="Создано лобби для игры в мафию", colour=disnake.Colour.random(),
                              description=f"Автор лобби: {interaction.author.name}")
        await interaction.response.send_message(content='лобби успешно создано', ephemeral=True)
        buttons = LobbyButtons(host_id, lobby_interaction_obj)
        invite_msg = await interaction.channel.send(embed=embed, view=buttons)
        lobby_invitation_messages[host_id] = invite_msg

    @commands.slash_command(name='удалить_лобби', description='безвозвратно удалить созданное лобби')
    async def delete_mafia_lobby(self, interaction: disnake.ApplicationCommandInteraction):
        host_id = interaction.author.id
        await lobby_interaction_obj.delete(host_id)
        await interaction.response.send_message(content='лобби успешно удалено', ephemeral=True)
        msg = lobby_invitation_messages.get(host_id)
        await msg.delete()

    @commands.slash_command(name='найти_игрока_в_лобби', description='узнать, является ли игрок частью активного лобби')
    async def find_player_in_lobby(self, interaction: disnake.ApplicationCommandInteraction, user: disnake.User):
        user_id = user.id
        res = mafia.find_player_in_lobby(user_id)
        msg = "Игрок является частью активного лобби" if res else "Игрок не является частью какого-либо лобби"
        await interaction.response.send_message(content=msg, ephemeral=True)

    @commands.slash_command(name='найти_игрока_в_игре', description='узнать, является ли игрок частью активной игры')
    async def find_player_in_game(self, interaction: disnake.ApplicationCommandInteraction, user: disnake.User):
        user_id = user.id
        res = mafia.find_player_in_game(user_id)
        msg = f"Игрок является частью активной игры. Хост:{res}" \
            if res else "Игрок не является частью какой-либо игры"
        await interaction.response.send_message(content=msg, ephemeral=True)

    @commands.slash_command(name='найти_игрока', description='узнать, является ли игрок частью активной игры')
    async def find_player(self, interaction: disnake.ApplicationCommandInteraction, user: disnake.User):
        user_id = user.id
        lobby, game = mafia.find_player_in_lobby(user_id), mafia.find_player_in_game(user_id)
        if lobby:
            await interaction.response.send_message(content=f"Игрок является частью активного лобби. Хост: <@{lobby}>",
                                                    ephemeral=True)
        elif game:
            await interaction.response.send_message(content=f"Игрок является частью активной игры. Хост: <@{game}>",
                                                    ephemeral=True)
        else:
            await interaction.response.send_message(content="Игрок не является частью какого-либо лобби/игры",
                                                    ephemeral=True)
