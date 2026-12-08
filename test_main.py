from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, Mock

import discord
import main


class MoveTests(IsolatedAsyncioTestCase):
    async def send_message(self, category="Help", position=1, own=False):
        channel = Mock(spec=discord.TextChannel)
        channel.position = position
        channel.category = SimpleNamespace(name=category, text_channels=[channel, SimpleNamespace(position=2)])
        channel.move = AsyncMock()
        message = SimpleNamespace(channel=channel, author=main.client.user if own else object(), created_at=0)
        await main.on_message(message)
        return channel.move

    async def test_moves_eligible_channel(self):
        (await self.send_message()).assert_awaited_once_with(end=True)

    async def test_leaves_bottom_channel(self):
        (await self.send_message(position=2)).assert_not_awaited()

    async def test_ignores_other_category(self):
        (await self.send_message(category="General")).assert_not_awaited()

    async def test_ignores_own_message(self):
        (await self.send_message(own=True)).assert_not_awaited()
