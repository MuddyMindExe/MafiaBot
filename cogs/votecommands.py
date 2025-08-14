import disnake
from disnake.ext import commands
import mafia

vote_interaction_obj = mafia.AsyncVoteInteraction()


class VoteInteractionCommands(commands.Cog):
    @commands.slash_command(name='добавить_голос', description='добавляет ваш голос в текущей игре')
    async def add_vote(self, interaction: disnake.ApplicationCommandInteraction,
                       host: disnake.User = commands.Param(name="ведущий", description='тегните хоста вашей игры'),
                       target: disnake.User = commands.Param(name='голос', description='тегните цель вашего голоса')):
        host_id = host.id
        inter_id = interaction.author.id
        target_id = target.id
        try:
            await vote_interaction_obj.add_vote(host_id, inter_id, target_id)
            await interaction.response.send_message(content='Ваш голос успешно добавлен',
                                                    ephemeral=True)
        except mafia.GeneralErrors.ObjNotExists:
            await interaction.response.send_message(content='Вы не являетесь участником активного голосования',
                                                    ephemeral=True)

    @commands.slash_command(name='удалить_голос',
                            description='удалить свой сделанный голос (вам придется голосовать повторно')
    async def delete_vote(self, interaction: disnake.ApplicationCommandInteraction,
                          host: disnake.User = commands.Param(name="ведущий", description='тегните хоста вашей игры')):
        host_id = host.id
        inter_id = interaction.author.id
        try:
            await vote_interaction_obj.remove_vote(host_id, inter_id)
            await interaction.response.send_message(content='Ваш голос успешно удален, голосуйте снова', ephemeral=True)
        except mafia.GeneralErrors.ObjNotExists:
            await interaction.response.send_message(content='Вы не являетесь участником активного голосования',
                                                    ephemeral=True)
