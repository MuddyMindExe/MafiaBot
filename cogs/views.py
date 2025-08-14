import disnake


class LobbyButtons(disnake.ui.View):
    def __init__(self, host_id, lobby_interaction_obj):
        super().__init__()
        self.host_id = host_id
        self.lobby_interaction_obj = lobby_interaction_obj

    @disnake.ui.button(label="Войти", style=disnake.ButtonStyle.success)
    async def red_button(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):
        player_id = interaction.user.id
        await interaction.response.send_message("Ты присоединился к лобби!", ephemeral=True)
        await self.lobby_interaction_obj.add_player(self.host_id, player_id)

    @disnake.ui.button(label="Выйти", style=disnake.ButtonStyle.danger)
    async def green_button(self, button: disnake.ui.Button, interaction: disnake.MessageInteraction):

        player_id = interaction.user.id
        await interaction.response.send_message("Ты покинул лобби!", ephemeral=True)
        await self.lobby_interaction_obj.remove_player(self.host_id, player_id)
