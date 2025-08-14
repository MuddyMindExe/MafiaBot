import disnake
from disnake.ext import commands
import mafia

game_interaction_obj = mafia.AsyncGameInteraction()


class GameInteractionCommands(commands.Cog):
    @staticmethod
    async def notify(user: disnake.User, msg: str):
        await user.dm_channel.send(msg)

    @commands.slash_command(name='начать_игру', description='закрыть существующее лобби и начать игру')
    async def start_mafia_game(self, interaction: disnake.ApplicationCommandInteraction):
        host_id = interaction.author.id
        try:
            players = await game_interaction_obj.start(host_id)
            await interaction.response.send_message(content="Игра успешно создана! Возможность присоединиться отключена",
                                                    ephemeral=True)
            for key, value in players:
                user = await interaction.client.fetch_user(key)
                await GameInteractionCommands.notify(user, f"Ваша роль: {value.__class__.__name__}")

        except mafia.LobbyErrors.LobbyNotFoundError:
            await interaction.response.send_message(content="Вы не являетесь хостом лобби",
                                                    ephemeral=True)
        except mafia.GameErrors.NotEnoughPlayersError:
            await interaction.response.send_message(content="В вашем лобби недостаточно игроков для старта",
                                                    ephemeral=True)

    @commands.slash_command(name='удалить_игру', description='удалить активную игру (это действие нельзя отменить')
    async def delete_mafia_game(self, interaction: disnake.ApplicationCommandInteraction):
        host_id = interaction.author.id
        await game_interaction_obj.delete(host_id)
        await interaction.response.send_message(content="Игра успешно закончена", ephemeral=True)

    @commands.slash_command(name='день', description='начать день и запустить обсуждение')
    async def day(self, interaction: disnake.ApplicationCommandInteraction):
        host_id = interaction.author.id
        try:
            await game_interaction_obj.day(host_id)
            await interaction.response.send_message(content="Вы изменили время суток на день", ephemeral=True)
        except mafia.GameErrors.TimeError:
            await interaction.response.send_message(content="В данной игре и так действует день", ephemeral=True)

    @commands.slash_command(name='ночь', description='начать ночь и дать игрокам возможность действовать')
    async def night(self, interaction: disnake.ApplicationCommandInteraction):
        host_id = interaction.author.id
        try:
            await game_interaction_obj.night(host_id)
            await interaction.response.send_message(content="Вы изменили время суток на ночь", ephemeral=True)
        except mafia.GameErrors.TimeError:
            await interaction.response.send_message(content="В данной игре и так действует ночь", ephemeral=True)

    @commands.slash_command(name='убить', description='мафия выбирает игрока, которого хочет убить')
    async def kill(self, interaction: disnake.ApplicationCommandInteraction, target: disnake.User):
        inter_id = interaction.author.id
        target_id = target.id
        await game_interaction_obj.move(inter_id, target_id, mafia.Mafia)

    @commands.slash_command(name='вылечить', description='доктор выбирает игрока, которого хочет вылечить')
    async def revive(self, interaction: disnake.ApplicationCommandInteraction, target: disnake.User):
        inter_id = interaction.author.id
        target_id = target.id
        await game_interaction_obj.move(inter_id, target_id, mafia.Mafia)

    @commands.slash_command(name='раскрыть', description='шериф выбирает игрока, чью роль он хочет раскрыть')
    async def show(self, interaction: disnake.ApplicationCommandInteraction, target: disnake.User):
        inter_id = interaction.author.id
        target_id = target.id
        await game_interaction_obj.move(inter_id, target_id, mafia.Mafia)
