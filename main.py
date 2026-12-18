import asyncio
import logging

from config import bot, dp
from handlers import commands, fsm_library
from database.main_db import create_table


async def on_startup():
    await create_table()
    print("Бот включен!")


dp.include_router(commands.router_commands)
dp.include_router(fsm_library.router_fsm)

dp.startup.register(on_startup)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))