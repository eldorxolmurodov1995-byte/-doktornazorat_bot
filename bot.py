from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.enums import ParseMode
import asyncio

TOKEN ="8853065681:AAEsd6cH_EmLeW6KVBsQUfR68nww4zaJUl4"
bot = Bot(token=TOKEN)
dp = Dispatcher()
@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Salom doktor 👨‍⚕️ Bot ishladi!")
async def main():
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
